"""R007: one standard Lean version, declared once, derived everywhere, with a check for behind."""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

import pytest

from lean_mcp import standard

ROOT = Path(__file__).parent.parent
FIXTURES = Path(__file__).parent / "fixtures"
VERSION_LITERAL = re.compile(r"\bv?4\.\d+\.\d+\b")
# Files that may carry a version literal: the lock, the changelog, the older-version fixture
# and the specs that explain the rule.
ALLOWED = {"uv.lock", "CHANGELOG.md"}


# spec: CONN-LEAN-MCP-R007
def test_the_standard_is_one_stable_toolchain_spec():
    assert re.fullmatch(
        r"leanprover/lean4:v\d+\.\d+\.\d+", standard.standard_toolchain()
    )
    assert standard.standard_toolchain().endswith(standard.standard_version())


# spec: CONN-LEAN-MCP-R007
def test_the_fixtures_derive_from_the_standard():
    derived = [
        "tiny",
        "tiny_sorry",
        "tiny_module",
        "tiny_defsorry",
    ]
    for name in derived:
        pin = FIXTURES / name / "lean-toolchain"
        assert pin.is_symlink(), f"{name} must link to the standard, not copy it"
        assert pin.read_text().strip() == standard.standard_toolchain()


# spec: CONN-LEAN-MCP-R007
def test_no_other_file_names_the_version():
    tracked = subprocess.run(
        ["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True
    ).stdout.split()
    holders = []
    for name in tracked:
        path = ROOT / name
        if (
            name in ALLOWED
            or name.startswith(("specs/", "tests/", "pages/"))
            or name == "lean_mcp/standard-toolchain"
            or path.is_symlink()
            or not path.is_file()
        ):
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        if VERSION_LITERAL.search(text):
            holders.append(name)
    assert holders == []


# spec: CONN-LEAN-MCP-R007
def test_behind_compares_stable_releases():
    assert standard.behind("v4.38.0", standard="4.37.1")
    assert standard.behind("v5.0.0", standard="4.37.1")
    assert not standard.behind("v4.37.1", standard="4.37.1")
    assert not standard.behind("v4.15.0", standard="4.37.1")
    with pytest.raises(ValueError):
        standard.behind("v4.38.0-rc1", standard="4.37.1")


# spec: CONN-LEAN-MCP-R007
def test_the_check_exits_nonzero_when_behind(capsys):
    newer = f"v{standard.release_key(standard.standard_version())[0]}.999.0"
    assert standard.main(["--check"], latest=lambda: newer) == 1
    assert "behind" in capsys.readouterr().out
    assert standard.main(["--check"], latest=standard.standard_version) == 0
    assert "current" in capsys.readouterr().out


# spec: CONN-LEAN-MCP-R007
def test_the_module_prints_the_spec_the_image_and_workflow_install():
    out = subprocess.run(
        [sys.executable, "-m", "lean_mcp.standard"],
        capture_output=True,
        text=True,
        check=True,
    ).stdout
    assert out.strip() == standard.standard_toolchain()
