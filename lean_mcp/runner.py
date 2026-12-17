"""The one place the connector starts a Lean process.

Every `lean` and `lake` call is a subprocess with no shell, a minimal
environment, a working directory inside the workspace root and a timeout.
Project code (a lakefile, a macro, a tactic) runs only inside that subprocess.
"""

from __future__ import annotations

import json
import os
import re
import signal
import subprocess
from dataclasses import dataclass
from pathlib import Path

DEFAULT_TIMEOUT_S = 600
_PASS_ENV = (
    "PATH",
    "HOME",
    "ELAN_HOME",
    "LANG",
    "TMPDIR",
    "XDG_CACHE_HOME",
    "MATHLIB_CACHE_DIR",
)
_VERSION = re.compile(r"\(version ([^,)\s]+)")
_PIN = re.compile(r":v?([0-9][^\s]*)\s*$")
_SPEC = re.compile(r"^[A-Za-z0-9._/:+-]+$")
_DEFAULT_ORIGIN = "leanprover/lean4"
# Packages that ship prebuilt binaries: building one from source takes hours, so a copy
# without its build output is refused before any build starts. Value: a file the build leaves.
PREBUILT_PACKAGES = {"mathlib": "Mathlib.olean"}


class LeanRefusal(Exception):
    """A typed refusal. The message starts with the stable code."""

    def __init__(self, code: str, detail: str) -> None:
        super().__init__(f"{code}: {detail}")
        self.code = code
        self.detail = detail


@dataclass(frozen=True)
class Completed:
    """One finished subprocess."""

    returncode: int
    stdout: str
    stderr: str


class LeanRunner:
    """Runs `lean` and `lake` for one workspace root."""

    def __init__(
        self,
        root: Path,
        timeout_s: int = DEFAULT_TIMEOUT_S,
        lake: str = "lake",
        pinned: str = "",
    ) -> None:
        self.root = root.resolve()
        self.timeout_s = timeout_s
        self.lake = lake
        self.pinned = pinned

    @classmethod
    def from_env(cls) -> LeanRunner:
        """Build the runner from `LEAN_WORKSPACE_ROOT`, `LEAN_TIMEOUT_S`, `LAKE_BIN` and `LEAN_TOOLCHAIN`."""
        root = os.environ.get("LEAN_WORKSPACE_ROOT", "")
        if not root:
            raise LeanRefusal(
                "WORKSPACE_UNSET",
                "set LEAN_WORKSPACE_ROOT to the directory that holds the projects",
            )
        return cls(
            Path(root),
            int(os.environ.get("LEAN_TIMEOUT_S", DEFAULT_TIMEOUT_S)),
            os.environ.get("LAKE_BIN", "lake"),
            os.environ.get("LEAN_TOOLCHAIN", ""),
        )

    def project(self, project_dir: str) -> Path:
        """Resolve `project_dir` inside the root and require a lakefile."""
        path = (self.root / project_dir).resolve()
        if path != self.root and self.root not in path.parents:
            raise LeanRefusal(
                "PATH_OUTSIDE_WORKSPACE", "the project is outside the workspace root"
            )
        if (
            not (path / "lakefile.lean").is_file()
            and not (path / "lakefile.toml").is_file()
        ):
            raise LeanRefusal(
                "PROJECT_NOT_FOUND", "no lakefile.lean or lakefile.toml in the project"
            )
        return path

    def run(self, args: list[str], cwd: Path) -> Completed:
        """Run `lake <args>` in `cwd`; kill the whole process group on timeout."""
        env = {key: os.environ[key] for key in _PASS_ENV if key in os.environ}
        try:
            proc = subprocess.Popen(
                [self.lake, *args],
                cwd=cwd,
                env=env,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                start_new_session=True,
            )
        except FileNotFoundError as error:
            raise LeanRefusal(
                "TOOLCHAIN_MISSING", f"{self.lake} is not installed"
            ) from error
        try:
            out, err = proc.communicate(timeout=self.timeout_s)
        except subprocess.TimeoutExpired as error:
            os.killpg(proc.pid, signal.SIGKILL)
            proc.communicate()
            raise LeanRefusal(
                "CHECK_TIMEOUT", f"no result within {self.timeout_s} seconds"
            ) from error
        return Completed(proc.returncode, out, err)

    def pin_spec(self, project: Path) -> str:
        """The toolchain spec the project's `lean-toolchain` names, normalised, or empty."""
        pin_file = project / "lean-toolchain"
        if not pin_file.is_file():
            return ""
        text = pin_file.read_text(encoding="utf-8").strip()
        if not text or not _SPEC.match(text):
            raise LeanRefusal(
                "TOOLCHAIN_MISSING",
                "the project's lean-toolchain is not a toolchain name",
            )
        origin, _, tag = text.rpartition(":")
        if not origin:
            origin, tag = _DEFAULT_ORIGIN, text
        if tag[:1].isdigit():
            tag = f"v{tag}"
        return f"{origin}:{tag}"

    def installed(self, spec: str) -> bool | None:
        """Whether elan has `spec` installed; `None` when there is no elan home to ask."""
        home = Path(os.environ.get("ELAN_HOME") or Path.home() / ".elan")
        toolchains = home / "toolchains"
        if not toolchains.is_dir():
            return None
        return (toolchains / spec.replace("/", "--").replace(":", "---")).is_dir()

    def toolchain_version(self, project: Path) -> str:
        """The exact Lean version that will check `project`.

        The project's `lean-toolchain` decides which installed toolchain runs. A toolchain
        that is not installed is refused with the command that installs it, so elan never
        downloads one on its own. `LEAN_TOOLCHAIN`, when set, limits the host to one version.
        """
        spec = self.pin_spec(project)
        if spec and self.installed(spec) is False:
            raise LeanRefusal(
                "TOOLCHAIN_MISSING",
                f"{spec} is not installed; install it with: elan toolchain install {spec}",
            )
        done = self.run(["env", "lean", "--version"], project)
        found = _VERSION.search(done.stdout)
        if done.returncode != 0 or not found:
            raise LeanRefusal("TOOLCHAIN_MISSING", "lean did not report a version")
        version = found.group(1)
        pin = self.pinned.removeprefix("v") or _pin_of(project)
        if pin and pin != version:
            raise LeanRefusal(
                "TOOLCHAIN_MISMATCH", f"pinned {pin}, installed {version}"
            )
        return version

    def require_dependencies(self, project: Path) -> None:
        """Refuse a project whose dependencies are absent or, for Mathlib, not built.

        The connector never downloads: it runs offline on what the host holds. A package of
        `lake-manifest.json` that is not on disk, or a prebuilt package without its build
        output, would make `lake` fetch or compile for hours, so it is refused up front.
        """
        manifest = project / "lake-manifest.json"
        if not manifest.is_file():
            return
        try:
            data = json.loads(manifest.read_text(encoding="utf-8"))
        except ValueError as error:
            raise LeanRefusal(
                "DEPENDENCY_MISSING", "lake-manifest.json is not valid JSON"
            ) from error
        packages_dir = project / data.get("packagesDir", ".lake/packages")
        for package in data.get("packages", []):
            name = str(package.get("name", ""))
            if package.get("type") == "path" or not name:
                continue
            where = packages_dir / name
            if not where.is_dir():
                raise LeanRefusal(
                    "DEPENDENCY_MISSING",
                    f"package {name} is not on this host; run `lake update` in the project "
                    "once with network access (this connector never downloads)",
                )
            marker = PREBUILT_PACKAGES.get(name.lower())
            if marker and not (where / ".lake/build/lib/lean" / marker).is_file():
                raise LeanRefusal(
                    "DEPENDENCY_NOT_BUILT",
                    f"package {name} has no build output; run `lake exe cache get` in the "
                    "project once to fetch it (building it from source takes hours)",
                )


def _pin_of(project: Path) -> str:
    """The version named by the project's `lean-toolchain` file, or empty."""
    pin_file = project / "lean-toolchain"
    if not pin_file.is_file():
        return ""
    found = _PIN.search(pin_file.read_text(encoding="utf-8").strip())
    return found.group(1) if found else ""
