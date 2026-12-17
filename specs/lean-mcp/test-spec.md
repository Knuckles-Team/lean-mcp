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

## Row test entries

- `CONN-LEAN-MCP-R006`: `tests/test_scion_0_16.py::test_the_scion_sdk_0_16_line_is_served` — parses pyproject.toml, asserts every scion-sdk requirement holds >=0.16.0,<0.17, reads uv.lock for a resolved 0.16.x scion-sdk, and imports the SDK RefusalError the served refusals ride on.

## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-LEAN-MCP-R006` | n/a: the row reads a manifest and a lock, it takes no input | n/a: the dependency set is fixed by pyproject.toml | n/a: resolution is single-threaded at build time | n/a: the manifest and the lock resolve whole or not at all | n/a: reading them is a pure read | n/a: no I/O beyond the local files | n/a: the row holds no credential | `CONN-LEAN-MCP-R006` (the bound test fails when a pin leaves the 0.16 line or the lock resolves another line) |
| `CONN-LEAN-MCP-R030.1` | CONN-LEAN-MCP-R030.1 | CONN-LEAN-MCP-R030.1 | n/a: a prepare run holds a lock file for its toolchain and a second prepare waits at most `LEAN_TIMEOUT_S` | CONN-LEAN-MCP-R030.1 | n/a: a repeat prepare finds the manifest digest unchanged and builds nothing | CONN-LEAN-MCP-R030.2 | n/a: the row checks no principal; the served operation of its entry point checks scope | n/a: no stored format changes |
| `CONN-LEAN-MCP-R030.2` | CONN-LEAN-MCP-R030.2 | CONN-LEAN-MCP-R030.2 | n/a: each process has its own group and limits | CONN-LEAN-MCP-R030.2 (a killed group leaves no child process) | n/a: a refused check has no side effect beyond its scratch directory, which the runner removes | CONN-LEAN-MCP-R030.2 | n/a: the row checks no principal; the served operation of its entry point checks scope | n/a: no stored format changes |
| `CONN-LEAN-MCP-R032` | n/a: the row takes no caller input | n/a: the claim kinds are validated by R033.1 | n/a: each check has its own subprocess | CONN-LEAN-MCP-R032 | n/a: a repeat check gives the same result for the same cache digest | CONN-LEAN-MCP-R030.2 | n/a: the connector applies no principal | n/a: no stored format changes |
| `CONN-LEAN-MCP-R033.1` | CONN-LEAN-MCP-R033.1 | CONN-LEAN-MCP-R033.1 | n/a: staging uses a private temporary directory per call | n/a: the row returns a value or refuses | n/a: staging is removed after the call | CONN-LEAN-MCP-R030.2 | n/a: the row checks no principal; the served operation of its entry point checks scope | n/a: no stored format changes |
| `CONN-LEAN-MCP-R033.2` | CONN-LEAN-MCP-R033.2 | CONN-LEAN-MCP-R033.2 | n/a: each claim is one process | CONN-LEAN-MCP-R033.6 | n/a: the claim is a pure function of the description and the toolchain | CONN-LEAN-MCP-R033.6 | n/a: the row checks no principal; the served operation of its entry point checks scope | n/a: no stored format changes |
| `CONN-LEAN-MCP-R033.3` | CONN-LEAN-MCP-R033.3 | CONN-LEAN-MCP-R033.3 | n/a: each claim is one process | CONN-LEAN-MCP-R033.6 | n/a: the claim is a pure function | CONN-LEAN-MCP-R033.6 | n/a: the row checks no principal; the served operation of its entry point checks scope | n/a: no stored format changes |
| `CONN-LEAN-MCP-R033.4` | CONN-LEAN-MCP-R033.4 | CONN-LEAN-MCP-R033.4 | n/a: each claim is one process | CONN-LEAN-MCP-R033.6 | n/a: the claim is a pure function of the description, the box and the cache digest | CONN-LEAN-MCP-R033.6 | n/a: the row checks no principal; the served operation of its entry point checks scope | n/a: no stored format changes |
| `CONN-LEAN-MCP-R033.5` | n/a: the row takes no caller input | n/a: the levels are produced by the connector, not read from a caller | n/a: the function is pure | CONN-LEAN-MCP-R033.6 | n/a: pure | n/a: assembly does no unbounded work | n/a: the connector applies no principal | n/a: no stored format changes |
| `CONN-LEAN-MCP-R033.6` | CONN-LEAN-MCP-R033.6 | n/a: invalid descriptions are refused by R033.1 | n/a: claims do not share state | CONN-LEAN-MCP-R033.6 | n/a: a retry is a new call with a new result | CONN-LEAN-MCP-R033.6 | n/a: the connector applies no principal | n/a: no stored format changes |
| `CONN-LEAN-MCP-R035` | CONN-LEAN-MCP-R035 | CONN-LEAN-MCP-R035 | n/a: each call is one process | CONN-LEAN-MCP-R035 | n/a: the claim is a pure function of the two values | CONN-LEAN-MCP-R030.2 | n/a: the connector applies no principal | n/a: no stored format changes |
| `CONN-LEAN-MCP-R036` | n/a: the row takes no caller input. | CONN-LEAN-MCP-R036 (the declaration lists the class once). | n/a: the declaration is static data. | n/a: the declaration loads whole or fails closed. | n/a: loading is repeatable. | n/a: loading has no wait. | n/a: the read follows the scope of the declaration. | n/a: no stored format changes. |

## Network check tests

- **T-001** (`CONN-LEAN-MCP-R030.1`): Tests prepare a toolchain, check with `LEAN_OFFLINE=1` (passes) and check an unprepared toolchain (refused). (`tests/test_offline_cache.py::test_a_warm_cache_checks_offline_and_a_cold_cache_refuses_cache_miss`) (planned).
- **T-002** (`CONN-LEAN-MCP-R030.2`): Tests run a project that allocates past the memory limit and one that prints past the output limit; both are refused with the named limit. (`tests/test_resource_limits.py::test_a_check_that_allocates_past_the_limit_is_killed_and_refused`) (planned).
- **T-003** (`CONN-LEAN-MCP-R032`): A test runs a network check with no framework toolchain; the bound claims are under `not_stated` and the structural claims are still returned. (`tests/test_network_check_framework.py::test_missing_framework_toolchain_lists_bound_claims_as_not_stated`) (planned).
- **T-004** (`CONN-LEAN-MCP-R033.1`): Tests send a good description, one with a wrong digest and one with an unknown operator name; only the first stages. (`tests/test_network_check.py::test_a_description_with_a_wrong_digest_is_refused_and_no_source_is_written`) (planned).
- **T-005** (`CONN-LEAN-MCP-R033.2`): A test checks a small perceptron against its hand-counted parameter count and memory; a wrong count in a staged module fails the receipt. (`tests/test_network_check.py::test_structural_claims_of_a_small_perceptron_are_proved_with_receipts`) (planned).
- **T-006** (`CONN-LEAN-MCP-R033.3`): Tests check a description with an operator the profile lacks and one the checker lacks. (`tests/test_network_check.py::test_an_operator_outside_the_profile_is_a_checked_false_claim`) (planned).
- **T-007** (`CONN-LEAN-MCP-R033.4`): Tests check a small dense network (bound returned), an attention description (`METHOD_NOT_APPLICABLE`) and a quantised description (no bound). (`tests/test_network_check_framework.py::test_a_dense_relu_network_gets_a_checked_output_bound_with_assumptions`) (planned).
- **T-008** (`CONN-LEAN-MCP-R033.5`): Tests assert the fixed list in a result and scan the tool text, prompts and skills for the three words. (`tests/test_network_check.py::test_result_lists_claims_not_made_and_no_surface_says_verified`) (planned).
- **T-009** (`CONN-LEAN-MCP-R033.6`): A test forces a timeout on the bound claim and sees the structural claims returned and the bound under `not_stated`. (`tests/test_network_check.py::test_one_timed_out_claim_leaves_the_finished_claims_in_the_result`) (planned).
- **T-010** (`CONN-LEAN-MCP-R035`): Tests match an equal structure and then change one layer width; the second is refused with the layer index. (`tests/test_export_match.py::test_a_changed_layer_width_in_the_export_is_a_mismatch_naming_the_layer`) (planned).
- **T-011** (`CONN-LEAN-MCP-R036`): A test reads the declaration and asserts the class `proofs` with the sensitivity read. (`tests/test_capability_declaration.py::test_the_connector_declares_the_proofs_class_with_read_sensitivity`) (planned).
