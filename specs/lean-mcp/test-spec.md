# CONN-LEAN-MCP — Test specification

| Test ID | Requirement | Proving test |
|---|---|---|
| T-001 | `CONN-LEAN-MCP-R001` | `tests/test_check.py::test_a_clean_proof_passes_with_standard_axioms` |
| T-002 | `CONN-LEAN-MCP-R001` | `tests/test_check.py::test_sorry_fails_the_receipt` |
| T-003 | `CONN-LEAN-MCP-R001` | `tests/test_check.py::test_nonstandard_axioms_are_reported` |
| T-004 | `CONN-LEAN-MCP-R001` | `tests/test_check.py::test_toolchain_mismatch_is_refused` |
| T-005 | `CONN-LEAN-MCP-R001` | `tests/test_runner.py::test_a_timeout_kills_the_process_and_refuses` |
| T-006 | `CONN-LEAN-MCP-R002` | `tests/test_extract.py::test_extract_returns_declarations_and_edges` |
| T-007 | `CONN-LEAN-MCP-R002` | `tests/test_extract.py::test_a_failed_build_is_refused` |
| T-008 | `CONN-LEAN-MCP-R003` | `tests/test_pack.py::test_pack_extends_core_and_redeclares_nothing` |
| T-009 | `CONN-LEAN-MCP-R004` | `tests/test_surface.py::test_every_tool_has_a_contract_a_prompt_and_a_skill` |
| T-010 | `CONN-LEAN-MCP-R003` | `tests/test_pack.py::test_every_class_reaches_both_parent_catalogs` |
| T-011 | `CONN-LEAN-MCP-R005` | `tests/test_bare_check.py::test_a_bare_statement_passes_with_the_connector_axioms` |
| T-012 | `CONN-LEAN-MCP-R005` | `tests/test_bare_check.py::test_the_connector_stages_the_generated_module` |
| T-013 | `CONN-LEAN-MCP-R005` | `tests/test_bare_check.py::test_a_sorry_travels_as_a_receipt` |
| T-014 | `CONN-LEAN-MCP-R005` | `tests/test_bare_check.py::test_a_failed_elaboration_fails_the_receipt` |
| T-015 | `CONN-LEAN-MCP-R005` | `tests/test_bare_check.py::test_empty_inputs_are_refused` |
| T-016 | `CONN-LEAN-MCP-R005` | `tests/test_bare_check.py::test_toolchain_mismatch_is_refused` |
| T-017 | `CONN-LEAN-MCP-R005` | `tests/test_bare_check.py::test_a_bare_check_refuses_paths_outside_the_workspace` |
| T-018 | `CONN-LEAN-MCP-R007` | `tests/test_repo_video_source.py::test_the_video_source_shape_is_valid` |
| T-019 | `CONN-LEAN-MCP-R007` | `tests/test_repo_video_source.py::test_the_video_source_stays_inside_the_sentence_ceiling` |
| T-020 | `CONN-LEAN-MCP-R007` | `tests/test_repo_video_source.py::test_the_video_source_names_its_grounding` |
| T-021 | `CONN-LEAN-MCP-R007` | `tests/test_repo_video_source.py::test_the_video_source_holds_no_private_content` |
| T-022 | `CONN-LEAN-MCP-R008` | `tests/test_repo_video_source.py::test_the_scene_content_digest_matches_the_sources` |
| T-023 | `CONN-LEAN-MCP-R008` | `tests/test_repo_video_source.py::test_the_readme_links_the_video_by_release_asset_url` |

## Row test entries

- `CONN-LEAN-MCP-R007`: `tests/test_repo_video_source.py::test_the_video_source_shape_is_valid` (with the ceiling, grounding and privacy tests beside it): the committed source validates against its shape, stays inside the sentence ceiling, names the document each sentence echoes, and holds no private content.
- `CONN-LEAN-MCP-R008`: `tests/test_repo_video_source.py::test_the_scene_content_digest_matches_the_sources` (with the release-asset embed test beside it): the recorded scene content digest matches the committed scene sources, and the README links the video by release asset URL.

- `CONN-LEAN-MCP-R006`: `tests/test_scion_0_16.py::test_the_scion_sdk_0_16_line_is_served` — parses pyproject.toml, asserts every scion-sdk requirement holds >=0.16.0,<0.17, reads uv.lock for a resolved 0.16.x scion-sdk, and imports the SDK RefusalError the served refusals ride on.

## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-LEAN-MCP-R006` | n/a: the row reads a manifest and a lock, it takes no input | n/a: the dependency set is fixed by pyproject.toml | n/a: resolution is single-threaded at build time | n/a: the manifest and the lock resolve whole or not at all | n/a: reading them is a pure read | n/a: no I/O beyond the local files | n/a: the row holds no credential | `CONN-LEAN-MCP-R006` (the bound test fails when a pin leaves the 0.16 line or the lock resolves another line) |
| `CONN-LEAN-MCP-R007` | `CONN-LEAN-MCP-R007` (an empty sentence or a broken palette color refuses, named by the bound test) | n/a: the bound test reads no external service | n/a: one test process reads the files | n/a: validation refuses before any upload | n/a: the suite reruns identically | n/a: the suite bounds the run | n/a: the test reads the checkout only | n/a: no state persists between releases |
| `CONN-LEAN-MCP-R008` | `CONN-LEAN-MCP-R008` (a stale digest refuses before any upload) | n/a: the README holds a plain release URL | n/a: one release cuts per version | n/a: a missing asset fails the release procedure | n/a: cutting the release is idempotent | n/a: the release procedure bounds the run | n/a: only the owner cuts a release | n/a: a removed release fails the embed check |
