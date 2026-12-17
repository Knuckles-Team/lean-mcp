"""R008 and R009: the project's toolchain decides, a missing one or a missing dependency is refused."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from lean_mcp.runner import Completed, LeanRefusal, LeanRunner

from .conftest import VERSION_OUT, info, make_api
from .test_check import replies

OLDER = "leanprover/lean4:v4.9.0"


def version_out(version: str) -> str:
    return f"Lean (version {version}, x86_64-unknown-linux-gnu, commit abc, Release)\n"


# spec: CONN-LEAN-MCP-R008
def test_the_receipt_names_the_version_of_the_project_pin(project):
    (project / "lean-toolchain").write_text(f"{OLDER}\n")
    answers = replies("'t' does not depend on any axioms")
    answers[("env", "lean", "--version")] = Completed(0, version_out("4.9.0"), "")
    api, runner = make_api(project, answers)
    runner.installed_specs = {OLDER}
    assert (
        api.check("proj", file="Proj.lean", declaration="t")["toolchain_version"]
        == "4.9.0"
    )


# spec: CONN-LEAN-MCP-R008
def test_a_missing_toolchain_is_refused_with_the_install_command_and_runs_nothing(
    project,
):
    (project / "lean-toolchain").write_text(f"{OLDER}\n")
    api, runner = make_api(project, replies(""))
    runner.installed_specs = {"leanprover/lean4:v4.15.0"}
    with pytest.raises(LeanRefusal) as caught:
        api.check("proj")
    assert caught.value.code == "TOOLCHAIN_MISSING"
    assert f"elan toolchain install {OLDER}" in caught.value.detail
    assert runner.calls == []


# spec: CONN-LEAN-MCP-R008
@pytest.mark.parametrize(
    "written", ["4.9.0", "v4.9.0", OLDER, "leanprover/lean4:4.9.0"]
)
def test_every_spelling_of_a_pin_names_the_same_toolchain(project, written):
    (project / "lean-toolchain").write_text(f"{written}\n")
    assert LeanRunner(project.parent).pin_spec(project) == OLDER


# spec: CONN-LEAN-MCP-R008
def test_the_installed_check_reads_the_elan_home_and_never_asks_the_network(
    project, monkeypatch, tmp_path
):
    home = tmp_path / "elan"
    (home / "toolchains" / "leanprover--lean4---v4.9.0").mkdir(parents=True)
    monkeypatch.setenv("ELAN_HOME", str(home))
    runner = LeanRunner(project.parent)
    assert runner.installed(OLDER) is True
    assert runner.installed("leanprover/lean4:v4.15.0") is False
    monkeypatch.setenv("ELAN_HOME", str(tmp_path / "none"))
    assert runner.installed(OLDER) is None


# spec: CONN-LEAN-MCP-R008
def test_the_host_pin_limits_the_host_to_one_version(project):
    answers = replies("'t' does not depend on any axioms")
    api, runner = make_api(project, answers)
    runner.pinned = "v4.9.0"
    with pytest.raises(LeanRefusal) as caught:
        api.check("proj")
    assert caught.value.code == "TOOLCHAIN_MISMATCH"


def manifest(project: Path, *packages: dict) -> None:
    (project / "lake-manifest.json").write_text(
        json.dumps(
            {
                "version": "1.1.0",
                "packagesDir": ".lake/packages",
                "packages": list(packages),
            }
        )
    )


def good(project: Path):
    return make_api(
        project,
        {
            ("env", "lean", "--version"): Completed(0, VERSION_OUT, ""),
            ("build",): Completed(0, "", ""),
            ("env", "lean", "--json"): Completed(
                0, info("'t' does not depend on any axioms"), ""
            ),
        },
    )


# spec: CONN-LEAN-MCP-R009
def test_a_package_that_is_not_on_the_host_is_refused_before_any_build(project):
    manifest(project, {"type": "git", "name": "batteries", "url": "x", "rev": "y"})
    api, runner = good(project)
    with pytest.raises(LeanRefusal) as caught:
        api.check("proj", file="Proj.lean", declaration="t")
    assert caught.value.code == "DEPENDENCY_MISSING"
    assert "batteries" in caught.value.detail
    assert ["build", "Proj"] not in runner.calls


# spec: CONN-LEAN-MCP-R009
def test_mathlib_without_its_binary_cache_is_refused_with_the_cache_command(project):
    manifest(project, {"type": "git", "name": "mathlib", "url": "x", "rev": "y"})
    (project / ".lake/packages/mathlib").mkdir(parents=True)
    api, runner = good(project)
    with pytest.raises(LeanRefusal) as caught:
        api.check("proj", file="Proj.lean", declaration="t")
    assert caught.value.code == "DEPENDENCY_NOT_BUILT"
    assert "lake exe cache get" in caught.value.detail
    assert all(call[0] != "build" for call in runner.calls)


# spec: CONN-LEAN-MCP-R009
def test_a_present_cached_package_and_a_path_package_pass(project):
    manifest(
        project,
        {"type": "git", "name": "mathlib", "url": "x", "rev": "y"},
        {"type": "path", "name": "local", "dir": "../local"},
    )
    built = project / ".lake/packages/mathlib/.lake/build/lib/lean"
    built.mkdir(parents=True)
    (built / "Mathlib.olean").write_bytes(b"")
    api, _ = good(project)
    assert api.check("proj", file="Proj.lean", declaration="t")["verdict"] == "pass"
