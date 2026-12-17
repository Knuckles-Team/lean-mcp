"""R005: the receipt of a bare statement and proof artifact check."""

from __future__ import annotations

import hashlib
from pathlib import Path

import pytest

from lean_mcp.api_client import BARE_CHECK, Api
from lean_mcp.runner import Completed, LeanRefusal
from lean_mcp.standard import standard_version

from .conftest import VERSION_OUT, FakeRunner, info, make_api


def replies(run_out: str = "", run_code: int = 0) -> dict:
    return {
        ("env", "lean", "--version"): Completed(0, VERSION_OUT, ""),
        ("env", "lean", "--json"): Completed(run_code, run_out, ""),
    }


CLEAN_AXIOMS = info(
    f"'{BARE_CHECK}' depends on axioms: [propext, Classical.choice, Quot.sound]"
)


# spec: CONN-LEAN-MCP-R005
def test_a_bare_statement_passes_with_the_connector_axioms(project):
    api, runner = make_api(project, replies(CLEAN_AXIOMS))
    receipt = api.check_statement("proj", statement="1 = 1", proof="rfl")
    assert receipt["verdict"] == "pass"
    assert receipt["has_sorry"] is False
    assert receipt["axioms"] == ["Classical.choice", "Quot.sound", "propext"]
    assert receipt["checker_id"] == "lean4"
    assert receipt["toolchain_version"] == standard_version()
    assert receipt["declaration"] == BARE_CHECK
    assert len(receipt["artifact_digest"]) == 64
    assert runner.calls[-1][:3] == ["env", "lean", "--json"]


# spec: CONN-LEAN-MCP-R005
def test_the_connector_stages_the_generated_module(project):
    seen: dict[str, str] = {}

    class CapturingRunner(FakeRunner):
        def run(self, args, cwd):
            if tuple(args[:3]) == ("env", "lean", "--json"):
                seen["source"] = Path(args[-1]).read_text(encoding="utf-8")
            return super().run(args, cwd)

    runner = CapturingRunner(project.parent, replies(CLEAN_AXIOMS))
    receipt = Api(runner).check_statement("proj", statement="1 = 1", proof="rfl")
    assert f"theorem {BARE_CHECK} : 1 = 1 := rfl" in seen["source"]
    assert f"#print axioms {BARE_CHECK}" in seen["source"]
    # The digest covers the staged module: one statement and proof agree on the
    # digest, and a changed artifact changes it.
    assert (
        receipt["artifact_digest"]
        == hashlib.sha256(seen["source"].encode("utf-8")).hexdigest()
    )


# spec: CONN-LEAN-MCP-R005
def test_a_sorry_travels_as_a_receipt(project):
    api, _ = make_api(
        project,
        replies(
            "\n".join(
                [
                    info(f"'{BARE_CHECK}' depends on axioms: [sorryAx]"),
                    "warning: declaration uses 'sorry'",
                ]
            )
        ),
    )
    receipt = api.check_statement("proj", statement="1 = 1", proof="sorry")
    assert receipt["has_sorry"] is True
    assert receipt["verdict"] == "fail"


# spec: CONN-LEAN-MCP-R005
def test_a_failed_elaboration_fails_the_receipt(project):
    api, _ = make_api(project, replies("error: unknown identifier", 1))
    receipt = api.check_statement("proj", statement="1 = 1", proof="rfl")
    assert receipt["verdict"] == "fail"
    assert receipt["axioms"] == []


# spec: CONN-LEAN-MCP-R005
def test_empty_inputs_are_refused(project):
    api, _ = make_api(project, replies(CLEAN_AXIOMS))
    with pytest.raises(LeanRefusal) as caught:
        api.check_statement("proj", statement="  ", proof="rfl")
    assert caught.value.code == "STATEMENT_INVALID"
    with pytest.raises(LeanRefusal) as caught:
        api.check_statement("proj", statement="1 = 1", proof="")
    assert caught.value.code == "PROOF_INVALID"


# spec: CONN-LEAN-MCP-R005
def test_toolchain_mismatch_is_refused(project):
    (project / "lean-toolchain").write_text("leanprover/lean4:v4.9.0\n")
    api, _ = make_api(project, replies(CLEAN_AXIOMS))
    with pytest.raises(LeanRefusal) as caught:
        api.check_statement("proj", statement="1 = 1", proof="rfl")
    assert caught.value.code == "TOOLCHAIN_MISMATCH"


# spec: CONN-LEAN-MCP-R005
def test_a_bare_check_refuses_paths_outside_the_workspace(project):
    api, _ = make_api(project, replies(CLEAN_AXIOMS))
    with pytest.raises(LeanRefusal) as caught:
        api.check_statement("../elsewhere", statement="1 = 1", proof="rfl")
    assert caught.value.code == "PATH_OUTSIDE_WORKSPACE"
