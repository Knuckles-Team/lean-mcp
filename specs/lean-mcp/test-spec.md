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

## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-LEAN-MCP-R006` | n/a: the row reads a manifest and a lock, it takes no input | n/a: the dependency set is fixed by pyproject.toml | n/a: resolution is single-threaded at build time | n/a: the manifest and the lock resolve whole or not at all | n/a: reading them is a pure read | n/a: no I/O beyond the local files | n/a: the row holds no credential | `CONN-LEAN-MCP-R006` (the bound test fails when a pin leaves the 0.16 line or the lock resolves another line) |
| `CONN-LEAN-MCP-R010` | CONN-LEAN-MCP-R010 | CONN-LEAN-MCP-R001 | n/a: each call writes a staging file and renames it, so two calls for one digest end with identical bytes | CONN-LEAN-MCP-R010 | n/a: exporting the same bytes again is idempotent by digest | CONN-LEAN-MCP-R010 | n/a: the connector holds no engine scope; the arbora door admits the call | n/a: the export format version is 1 and the engine window decides what it accepts |
| `CONN-LEAN-MCP-R033.1` | CONN-LEAN-MCP-R033.1 | CONN-LEAN-MCP-R001 | n/a: each call stages its own temporary directory | n/a: a refusal happens before any process starts, so nothing is left behind | n/a: the same request gives the same staged data | n/a: the request text limit is part of the invalid-input case | n/a: the connector holds no engine scope; the arbora door admits the call | n/a: the description schema is the one of the design engine |
| `CONN-LEAN-MCP-R033.2` | CONN-LEAN-MCP-R033.1 | CONN-LEAN-MCP-R001 | n/a: each call runs its own process | CONN-LEAN-MCP-R033.4 | n/a: the same description gives the same theorems | CONN-LEAN-MCP-R033.4 | n/a: the connector holds no engine scope; the arbora door admits the call | n/a: the arithmetic equals the design engine estimate, which the tests pin |
| `CONN-LEAN-MCP-R033.3` | CONN-LEAN-MCP-R033.1 | CONN-LEAN-MCP-R001 | n/a: each call runs its own process | CONN-LEAN-MCP-R033.4 | n/a: the same lists give the same claim | CONN-LEAN-MCP-R033.4 | n/a: the connector holds no engine scope; the arbora door admits the call | n/a: a new operator is one constant and one template change |
| `CONN-LEAN-MCP-R033.4` | CONN-LEAN-MCP-R033.1 | CONN-LEAN-MCP-R001 | n/a: groups run as separate processes and the result keeps claim order | CONN-LEAN-MCP-R033.4 | n/a: the same inputs give the same result apart from the run id | CONN-LEAN-MCP-R033.4 | n/a: the connector holds no engine scope; the arbora door admits the call | n/a: the response fields equal the engine type and no field is added |
| `CONN-LEAN-MCP-R033.5` | n/a: the row adds fields to receipts and takes one optional string argument | CONN-LEAN-MCP-R001 | n/a: the run id is random for each call | n/a: a receipt is built after the process ends | n/a: the digests are pure functions and the run id is new for each call | n/a: no timed path is added | n/a: the connector holds no engine scope; the arbora door admits the call | n/a: a receipt recorded before the fields decodes with empty fields on the engine side |
| `CONN-LEAN-MCP-R034` | n/a: the row takes no input | n/a: the names are read from tracked files | n/a: a read of files | CONN-LEAN-MCP-R034 (a place with the old name fails the test) | n/a: a read of files | n/a: one repository of bounded size | n/a: a name gives no right | CONN-LEAN-MCP-R034 (a registration under the old name is replaced in the same release) |

## Row test entries

- `CONN-LEAN-MCP-R006`: `tests/test_scion_0_16.py::test_the_scion_sdk_0_16_line_is_served` — parses pyproject.toml, asserts every scion-sdk requirement holds >=0.16.0,<0.17, reads uv.lock for a resolved 0.16.x scion-sdk, and imports the SDK RefusalError the served refusals ride on.
- `CONN-LEAN-MCP-R010`: `tests/test_export.py::test_an_export_returns_the_artifact_reference_and_metadata` (planned, L2) and the six tests of the row prove the metadata, the header, the cap, the three refusals and the read-only store.
- `CONN-LEAN-MCP-R033.1`: `tests/test_network_check.py::test_a_description_with_a_wrong_digest_is_refused_and_no_source_is_written` (planned, L1) sends a good description, a wrong digest and an unknown operator; only the first stages.
- `CONN-LEAN-MCP-R033.2`: `tests/test_network_check.py::test_structural_claims_of_a_small_perceptron_are_proved_with_receipts` (planned, L2) checks a small perceptron against its hand-counted parameters and memory.
- `CONN-LEAN-MCP-R033.3`: `tests/test_network_check.py::test_an_operator_outside_the_profile_is_a_checked_false_claim_naming_the_device_side` (planned, L1) checks a description with an operator the profile lacks and one the checker lacks.
- `CONN-LEAN-MCP-R033.4`: `tests/test_network_check.py::test_the_result_holds_each_kind_once_in_claims_or_not_stated` (planned, L1) and the vector test load the vectors that the engine tests load.
- `CONN-LEAN-MCP-R033.5`: `tests/test_receipt_binding.py::test_the_toolchain_digest_is_the_sha256_of_the_bare_version` (planned, L1) pins the digest of `4.37.1`.
- `CONN-LEAN-MCP-R034`: planned L1 `tests/test_name.py::test_every_place_gives_the_one_name`.
