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
| T-018 | `CONN-LEAN-MCP-R007` | `tests/test_standard.py::test_the_standard_is_one_stable_toolchain_spec` |
| T-019 | `CONN-LEAN-MCP-R007` | `tests/test_standard.py::test_the_fixtures_derive_from_the_standard` |
| T-020 | `CONN-LEAN-MCP-R007` | `tests/test_standard.py::test_no_other_file_names_the_version` |
| T-021 | `CONN-LEAN-MCP-R007` | `tests/test_standard.py::test_behind_compares_stable_releases` |
| T-022 | `CONN-LEAN-MCP-R007` | `tests/test_standard.py::test_the_check_exits_nonzero_when_behind` |
| T-023 | `CONN-LEAN-MCP-R007` | `tests/test_standard.py::test_the_module_prints_the_spec_the_image_and_workflow_install` |
| T-024 | `CONN-LEAN-MCP-R008` | `tests/test_toolchains.py::test_the_receipt_names_the_version_of_the_project_pin` |
| T-025 | `CONN-LEAN-MCP-R008` | `tests/test_toolchains.py::test_a_missing_toolchain_is_refused_with_the_install_command_and_runs_nothing` |
| T-026 | `CONN-LEAN-MCP-R008` | `tests/test_toolchains.py::test_every_spelling_of_a_pin_names_the_same_toolchain` |
| T-027 | `CONN-LEAN-MCP-R008` | `tests/test_toolchains.py::test_the_installed_check_reads_the_elan_home_and_never_asks_the_network` |
| T-028 | `CONN-LEAN-MCP-R008` | `tests/test_toolchains.py::test_the_host_pin_limits_the_host_to_one_version` |
| T-029 | `CONN-LEAN-MCP-R009` | `tests/test_toolchains.py::test_a_package_that_is_not_on_the_host_is_refused_before_any_build` |
| T-030 | `CONN-LEAN-MCP-R009` | `tests/test_toolchains.py::test_mathlib_without_its_binary_cache_is_refused_with_the_cache_command` |
| T-031 | `CONN-LEAN-MCP-R009` | `tests/test_toolchains.py::test_a_present_cached_package_and_a_path_package_pass` |
| T-032 | `CONN-LEAN-MCP-R009` | `tests/test_real_mathlib.py::test_real_mathlib_uses_the_binary_cache_and_never_starts_a_long_build` |
| T-033 | `CONN-LEAN-MCP-R008` | `tests/test_real_toolchain.py::test_real_projects_pinned_to_different_versions_each_run_on_their_own` |
| T-034 | `CONN-LEAN-MCP-R008` | `tests/test_real_toolchain.py::test_real_a_toolchain_that_is_not_installed_is_refused_and_not_downloaded` |
| T-035 | `CONN-LEAN-MCP-R008` | `tests/test_real_toolchain.py::test_real_sorry_in_a_definition_fails_through_the_build_warning` |
| T-036 | `CONN-LEAN-MCP-R008` | `tests/test_real_toolchain.py::test_real_extract_lists_only_what_a_person_wrote_and_finds_instances` |
| T-037 | `CONN-LEAN-MCP-R008` | `tests/test_real_toolchain.py::test_real_extract_and_check_read_a_project_that_uses_the_module_system` |
| T-038 | `CONN-LEAN-MCP-R007` | `tests/test_real_toolchain.py::test_real_receipt_names_the_standard_version_and_its_axioms` |
| T-050 | `CONN-LEAN-MCP-R011` | `tests/test_agent_rows.py` | The prompt `lean-operator` has exactly one row and the row names only tools the prompt holds. |
| T-051 | `CONN-LEAN-MCP-R012` | `tests/test_agent_rows.py` | The prompt `lean-verifier` has exactly one row and the row names only tools the prompt holds. |
| T-052 | `CONN-LEAN-MCP-R013` | `tests/test_connector_declaration.py::test_the_declaration_names_only_what_the_connector_serves` | Test: every named tool and parameter is served. |

## Row test entries

- `CONN-LEAN-MCP-R006`: `tests/test_scion_sdk_served.py::test_the_installed_scion_sdk_satisfies_every_declared_requirement` — reads every scion-sdk requirement from pyproject.toml, asserts the installed scion-sdk satisfies each, and drives the SDK RefusalError the served refusals ride on.

## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-LEAN-MCP-R006` | n/a: the row reads a manifest and the installed distribution, it takes no input | n/a: the dependency set is fixed by pyproject.toml | n/a: resolution is single-threaded at build time | n/a: an unsatisfied requirement fails the bound test whole | n/a: reading them is a pure read | n/a: no I/O beyond the local files | n/a: the row holds no credential | `CONN-LEAN-MCP-R006` (the bound test fails when the installed scion-sdk leaves a declared range) |
| `CONN-LEAN-MCP-R007` | n/a: the declaration is authored code | n/a: it needs only the SDK | n/a: read once at start | n/a: built whole | n/a: deterministic | n/a: bounded | n/a: it gates certification only | n/a: older SDKs never import the module |
