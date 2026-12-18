# CONN-LEAN-MCP — Quickstart

Run the proof of the export and the network check on a build host that has the pinned toolchain.

1. Set `LEAN_WORKSPACE_ROOT` to a directory that holds one small project.
2. Call `lean_export` for one theorem. Read the bytes through `lean-export://<export_digest>` and check the first four bytes are `PXCK`. The test is `tests/test_export.py::test_the_artifact_has_the_pxck_header_and_the_digest_covers_every_byte`.
3. Call `lean_check_network` with the small perceptron fixture. The result holds `shape_sound`, `parameter_count` and `memory_bytes` at level `proved`. The test is `tests/test_network_check.py::test_structural_claims_of_a_small_perceptron_are_proved_with_receipts`.

Run both checks with `pytest tests/test_export.py tests/test_network_check.py`; the real-toolchain scenario skips without `lake`.
