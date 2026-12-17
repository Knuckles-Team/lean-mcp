"""Shared fixtures: a fake runner that answers `lake` calls from a script."""

from __future__ import annotations

from pathlib import Path

import pytest

from lean_mcp.api_client import Api
from lean_mcp.runner import Completed, LeanRunner
from lean_mcp.standard import standard_toolchain, standard_version

VERSION_OUT = f"Lean (version {standard_version()}, x86_64-unknown-linux-gnu, commit abc, Release)\n"


class FakeRunner(LeanRunner):
    """Answers each `lake` call by its argument vector; records the calls."""

    def __init__(self, root: Path, replies: dict[tuple[str, ...], Completed]) -> None:
        super().__init__(root)
        self.replies = replies
        self.installed_specs: set[str] | None = None
        self.calls: list[list[str]] = []

    def installed(self, spec: str) -> bool | None:
        """Unknown unless a test names the installed toolchains."""
        if self.installed_specs is None:
            return None
        return spec in self.installed_specs

    def run(self, args: list[str], cwd: Path) -> Completed:
        self.calls.append(args)
        for key, reply in self.replies.items():
            if tuple(args[: len(key)]) == key:
                return reply
        return Completed(0, "", "")


@pytest.fixture
def project(tmp_path: Path) -> Path:
    root = tmp_path / "proj"
    root.mkdir()
    (root / "lakefile.toml").write_text('name = "proj"\n')
    (root / "lean-toolchain").write_text(standard_toolchain() + "\n")
    (root / "Proj.lean").write_text("theorem t : 1 = 1 := rfl\n")
    return root


def make_api(
    project: Path, replies: dict[tuple[str, ...], Completed]
) -> tuple[Api, FakeRunner]:
    runner = FakeRunner(project.parent, replies)
    return Api(runner), runner


def info(text: str) -> str:
    """One `lean --json` information line."""
    import json

    return json.dumps({"severity": "information", "data": text}) + "\n"
