"""Real checks on the fixture projects. Skipped when `lake` is not installed."""

from __future__ import annotations

import os
import shutil
import time
from pathlib import Path

import pytest

from lean_mcp.api_client import Api
from lean_mcp.runner import LeanRefusal, LeanRunner
from lean_mcp.standard import standard_version

FIXTURES = Path(__file__).parent / "fixtures"
pytestmark = pytest.mark.skipif(
    shutil.which("lake") is None, reason="the Lean toolchain is not installed"
)


# spec: CONN-LEAN-MCP-R001
def test_real_check_passes_a_clean_declaration():
    api = Api(LeanRunner(FIXTURES, timeout_s=900))
    receipt = api.check("tiny", file="Tiny.lean", declaration="double_eq")
    assert receipt["verdict"] == "pass"
    assert receipt["has_sorry"] is False


# spec: CONN-LEAN-MCP-R001
def test_real_check_fails_a_sorry():
    api = Api(LeanRunner(FIXTURES, timeout_s=900))
    receipt = api.check("tiny_sorry", file="TinySorry.lean", declaration="unfinished")
    assert receipt["has_sorry"] is True
    assert receipt["verdict"] == "fail"


# spec: CONN-LEAN-MCP-R005
def test_real_bare_check_passes_a_clean_statement():
    api = Api(LeanRunner(FIXTURES, timeout_s=900))
    receipt = api.check_statement("tiny", statement="1 = 1", proof="rfl")
    assert receipt["verdict"] == "pass"
    assert receipt["has_sorry"] is False


# spec: CONN-LEAN-MCP-R005
def test_real_bare_check_travels_a_sorry_as_a_receipt():
    api = Api(LeanRunner(FIXTURES, timeout_s=900))
    receipt = api.check_statement("tiny", statement="1 = 1", proof="sorry")
    assert receipt["has_sorry"] is True
    assert receipt["verdict"] == "fail"


# spec: CONN-LEAN-MCP-R002
def test_real_extract_lists_declarations_and_edges():
    api = Api(LeanRunner(FIXTURES, timeout_s=900))
    out = api.extract("tiny")
    kinds = {d["name"]: d["kind"] for d in out["declarations"]}
    assert kinds["double"] == "definition"
    assert kinds["double_eq"] == "theorem"
    assert {"from": "double_eq", "to": "double", "predicate": "dependsOn"} in out[
        "edges"
    ]


def names(out: dict) -> dict[str, str]:
    return {d["name"]: d["kind"] for d in out["declarations"]}


# spec: CONN-LEAN-MCP-R001
def test_real_receipt_names_the_standard_version_and_its_axioms():
    api = Api(LeanRunner(FIXTURES, timeout_s=900))
    receipt = api.check("tiny", file="Tiny.lean", declaration="double_eq")
    assert receipt["toolchain_version"] == standard_version()
    assert receipt["axioms"] == []


# spec: CONN-LEAN-MCP-R001
def test_real_sorry_in_a_definition_fails_through_the_build_warning():
    # No theorem is audited here, so only the build warning can reveal the `sorry`; Lean
    # quotes it with backticks in the newer versions and with straight quotes in the older.
    api = Api(LeanRunner(FIXTURES, timeout_s=900))
    receipt = api.check("tiny_defsorry", file="TinyDefSorry.lean")
    assert receipt["has_sorry"] is True
    assert receipt["verdict"] == "fail"


# spec: CONN-LEAN-MCP-R002
def test_real_extract_lists_only_what_a_person_wrote_and_finds_instances():
    api = Api(LeanRunner(FIXTURES, timeout_s=900))
    kinds = names(api.extract("tiny"))
    assert kinds["Point"] == "structure"
    assert kinds["instInhabitedPoint"] == "instance"
    assert not any(
        name.startswith("Point.")
        and name.rsplit(".", 1)[1]
        in {
            "casesOn",
            "recOn",
            "noConfusion",
            "noConfusionType",
            "ctorIdx",
            "sizeOf_spec",
            "injEq",
        }
        for name in kinds
    ), kinds


# spec: CONN-LEAN-MCP-R002
def test_real_extract_and_check_read_a_project_that_uses_the_module_system():
    api = Api(LeanRunner(FIXTURES, timeout_s=900))
    kinds = names(api.extract("tiny_module"))
    assert kinds["triple"] == "definition"
    assert kinds["triple_eq"] == "theorem"
    receipt = api.check("tiny_module", file="TinyModule.lean", declaration="triple_eq")
    assert receipt["verdict"] == "pass"


# spec: CONN-LEAN-MCP-R008
def test_real_projects_pinned_to_different_versions_each_run_on_their_own():
    api = Api(LeanRunner(FIXTURES, timeout_s=900))
    older = api.check("tiny_older", file="TinyOlder.lean", declaration="double_eq")
    newer = api.check("tiny", file="Tiny.lean", declaration="double_eq")
    assert older["verdict"] == newer["verdict"] == "pass"
    assert (
        older["toolchain_version"]
        == (FIXTURES / "tiny_older/lean-toolchain")
        .read_text()
        .strip()
        .rsplit(":v", 1)[1]
    )
    assert newer["toolchain_version"] == standard_version()
    assert older["toolchain_version"] != newer["toolchain_version"]
    assert api.extract("tiny_older")["toolchain_version"] == older["toolchain_version"]


# spec: CONN-LEAN-MCP-R008
def test_real_a_toolchain_that_is_not_installed_is_refused_and_not_downloaded(tmp_path):
    home = Path(os.environ.get("ELAN_HOME") or Path.home() / ".elan") / "toolchains"
    before = sorted(entry.name for entry in home.iterdir())
    project = tmp_path / "absent"
    project.mkdir()
    (project / "lakefile.toml").write_text('name = "absent"\n')
    (project / "lean-toolchain").write_text("leanprover/lean4:v4.0.0\n")
    started = time.monotonic()
    with pytest.raises(LeanRefusal) as caught:
        Api(LeanRunner(tmp_path, timeout_s=900)).check("absent")
    assert caught.value.code == "TOOLCHAIN_MISSING"
    assert "elan toolchain install leanprover/lean4:v4.0.0" in caught.value.detail
    assert time.monotonic() - started < 10
    assert sorted(entry.name for entry in home.iterdir()) == before
