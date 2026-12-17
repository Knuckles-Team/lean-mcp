"""R009 with the real toolchain: a Mathlib project is refused before it is built, and after the
binary cache is fetched one tiny theorem checks in seconds without compiling Mathlib.

The test needs network access and disk for Mathlib (see README, "Mathlib and disk"). Set
`LEAN_MATHLIB_WORKSPACE` to a directory to keep the downloaded copy between runs.
"""

from __future__ import annotations

import os
import shutil
import time
from pathlib import Path

import pytest

from lean_mcp.api_client import Api
from lean_mcp.runner import LeanRefusal, LeanRunner

FIXTURE = Path(__file__).parent / "fixtures" / "mathlib_tiny"
pytestmark = pytest.mark.skipif(
    shutil.which("lake") is None, reason="the Lean toolchain is not installed"
)


def build_outputs(project: Path) -> dict[str, int]:
    """Every file of the Mathlib build directory with its modification time."""
    root = project / ".lake/packages/mathlib/.lake/build"
    return {str(p): p.stat().st_mtime_ns for p in root.rglob("*") if p.is_file()}


# spec: CONN-LEAN-MCP-R009
@pytest.mark.timeout(3600)
def test_real_mathlib_uses_the_binary_cache_and_never_starts_a_long_build(
    tmp_path_factory,
):
    base = Path(
        os.environ.get("LEAN_MATHLIB_WORKSPACE") or tmp_path_factory.mktemp("mathlib")
    )
    base.mkdir(parents=True, exist_ok=True)
    project = base / "mathlib_tiny"
    if not project.exists():
        shutil.copytree(FIXTURE, project, ignore=shutil.ignore_patterns(".lake"))
    pinned_version = (project / "lean-toolchain").read_text().strip().rsplit(":v", 1)[1]
    runner = LeanRunner(base, timeout_s=3600)
    api = Api(runner)

    # Network step, as an operator would do it once: fetch the sources, not the build.
    if not (project / ".lake/packages/mathlib").is_dir():
        assert runner.run(["update"], project).returncode == 0
    mathlib_pin = (project / ".lake/packages/mathlib/lean-toolchain").read_text()
    assert mathlib_pin == (project / "lean-toolchain").read_text()

    # Without the cache the connector refuses at once instead of compiling for hours.
    marker = project / ".lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean"
    if not marker.is_file():
        started = time.monotonic()
        with pytest.raises(LeanRefusal) as caught:
            api.check("mathlib_tiny", file="MathlibTiny.lean")
        assert caught.value.code == "DEPENDENCY_NOT_BUILT"
        assert time.monotonic() - started < 30
        assert runner.run(["exe", "cache", "get"], project).returncode == 0
    assert marker.is_file()

    # With the cache one tiny theorem checks without any Mathlib file being rebuilt.
    before = build_outputs(project)
    started = time.monotonic()
    receipt = api.check(
        "mathlib_tiny", file="MathlibTiny.lean", declaration="two_mul_eq_add"
    )
    elapsed = time.monotonic() - started
    assert receipt["verdict"] == "pass"
    assert receipt["toolchain_version"] == pinned_version
    assert set(receipt["axioms"]) <= {"propext", "Classical.choice", "Quot.sound"}
    assert elapsed < 300, elapsed
    assert build_outputs(project) == before
