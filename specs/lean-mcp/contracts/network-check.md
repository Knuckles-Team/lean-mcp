# Network check contract (CONN-LEAN-MCP-R033)

Provider: lean-mcp CONN-LEAN-MCP-R033.1
Provider: lean-mcp CONN-LEAN-MCP-R033.2
Provider: lean-mcp CONN-LEAN-MCP-R033.3
Provider: lean-mcp CONN-LEAN-MCP-R033.4
Consumer: medulla MEDULLA-LEAN-JUSTIFICATION-R011.1
Consumer: medulla MEDULLA-LEAN-JUSTIFICATION-R011.2
Consumer: medulla MEDULLA-NETWORK-DESIGN-R001.5
Consumer: medulla MEDULLA-NETWORK-DESIGN-R004.1
Consumer: medulla MEDULLA-NETWORK-DESIGN-R004.3

## Wire shape

Request of `lean_check_network`: `description` (`{format, input_shape, layers: [{op, output_shape, params}]}`), `description_digest` (SHA-256 of its canonical JSON), `profile` (`{supported_operators, number_formats}`), `claims` (kinds wanted; empty means all seven) and an optional `toolchain`. Response: `description_digest`, `toolchain_version`, `checker_id` (`lean4`), `claims` and `not_stated`. A claim is `{kind, level, value, assumptions, detail, receipt}`; `kind` is one of `shape_sound`, `parameter_count`, `memory_bytes`, `operator_supported`, `output_bound`, `roundoff_bound`, `export_matches`; `level` is one of `proved`, `checked`, `tested`, `assumed`, `trusted`; `receipt` is the eleven-field receipt of `receipt.md` for a proved claim and null otherwise. Each requested kind is in `claims` or in `not_stated` (`{kind, reason}`), never both. The connector declares its operator list under `Operators:` in the tool description.

## Refusal codes

`DESCRIPTION_INVALID` (the engine records it as an unchecked claim), `CLAIM_KIND_UNKNOWN`, `TOOLCHAIN_MISMATCH` and `TOOLCHAIN_MISSING` (the engine maps both to `CHECKER_UNAVAILABLE`), `CHECK_TIMEOUT` (the engine maps it to `CHECK_TIMED_OUT`; a late group is a `not_stated` reason when other groups finished). Reasons under `not_stated`: `OPERATOR_UNSUPPORTED`, `CHECK_TIMEOUT`, `CLAIM_KIND_NOT_SERVED`.

## Authoritative types

The claim fields are authoritative in `lean_mcp/network_check.py` and `lean_mcp/receipt.py`. The engine type is `NetworkCheckResult` in `crates/medulla-types/src/proof.rs`.

## Test vectors

`tests/vectors/network_check_full.json`, `network_check_assumed.json` and `network_check_proved_failing.json`. The engine tests in `crates/medulla-prover/tests/vectors/` load the same files.
