"""The one standard Lean version of this repository, and the check that tells when it is behind.

`lean_mcp/standard-toolchain` is the only file that names the version. The fixture projects link
to it, the tests and the real-toolchain workflow read it, the container image installs what
`python -m lean_mcp.standard` prints, and the README names the file rather than a number.

    python -m lean_mcp.standard            print the toolchain spec to install
    python -m lean_mcp.standard --check    exit 1 when a newer stable Lean has been released
"""

from __future__ import annotations

import json
import re
import sys
import urllib.request
from collections.abc import Callable
from importlib import resources

LATEST_RELEASE_URL = "https://api.github.com/repos/leanprover/lean4/releases/latest"
_RELEASE = re.compile(r"^v?(\d+)\.(\d+)\.(\d+)$")


def standard_toolchain() -> str:
    """The toolchain spec elan installs, for example `leanprover/lean4:vX.Y.Z`."""
    text = (
        resources.files("lean_mcp")
        .joinpath("standard-toolchain")
        .read_text(encoding="utf-8")
    )
    return text.strip()


def standard_version() -> str:
    """The standard Lean version without the `v`, for example `X.Y.Z`."""
    return standard_toolchain().split(":", 1)[-1].removeprefix("v")


def release_key(tag: str) -> tuple[int, int, int]:
    """The ordering key of a stable release tag; a release candidate or nightly is not one."""
    found = _RELEASE.match(tag.strip())
    if not found:
        raise ValueError(f"not a stable Lean release tag: {tag!r}")
    major, minor, patch = found.groups()
    return int(major), int(minor), int(patch)


def fetch_latest_stable() -> str:
    """The tag of the newest stable Lean release, from the project's release list."""
    request = urllib.request.Request(
        LATEST_RELEASE_URL, headers={"Accept": "application/vnd.github+json"}
    )
    with urllib.request.urlopen(request, timeout=30) as reply:
        return str(json.load(reply)["tag_name"])


def behind(latest_tag: str, standard: str | None = None) -> bool:
    """Whether the standard version is older than `latest_tag`."""
    return release_key(latest_tag) > release_key(standard or standard_version())


def main(argv: list[str], latest: Callable[[], str] = fetch_latest_stable) -> int:
    """Print the standard, or with `--check` compare it with the newest stable release."""
    if "--check" not in argv:
        print(standard_toolchain())
        return 0
    newest = latest()
    if behind(newest):
        print(f"behind: standard is {standard_version()}, newest stable is {newest}")
        return 1
    print(f"current: standard {standard_version()}, newest stable {newest}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
