# Seam: the network check through the arbora door

Provider: lean-mcp CONN-LEAN-MCP-R033
Consumer: medulla MEDULLA-LEAN-JUSTIFICATION-R009.1
Consumer: medulla MEDULLA-LEAN-JUSTIFICATION-R009.2

## Wire shape

Request: the canonical network description with its `description_digest`, the supported operators and number format of the device profile, the claim kinds wanted and an optional `toolchain`. Response: `description_digest`, `toolchain_version`, `checker_id`, `cache_digest`, `claims` and `not_stated`. Each claim has `kind` (`shape_sound`, `parameter_count`, `memory_bytes`, `operator_supported`, `output_bound`, `roundoff_bound`, `export_matches`), `level` (`proved`, `checked`, `tested`, `assumed`, `trusted`), `value`, `assumptions`, `detail` and, for a proved claim, the seven-field receipt of `receipt.md`. `claims_not_made` is a fixed list. A claim the connector cannot state is under `not_stated` with a reason.

## Refusal codes

`DESCRIPTION_INVALID`, `TOOLCHAIN_MISMATCH`, `TOOLCHAIN_MISSING`, `CHECK_TIMEOUT`, `RESOURCE_LIMIT_EXCEEDED`, `CACHE_MISS`, `OPERATOR_UNSUPPORTED`, `METHOD_NOT_APPLICABLE`, `FRAMEWORK_TOOLCHAIN_MISSING` (the last four appear as `not_stated` reasons).

## Authoritative types

Authoritative in this repository: `lean_mcp/network_check.py` (planned) and `lean_mcp/receipt.py`. The engine type is `NetworkCheckResult` in medulla (`crates/medulla-types/src/proof.rs`, planned).

## Test vectors

`tests/vectors/network_check_small_perceptron.json`, `network_check_assumed_claim.json` and `network_check_failing_receipt.json` (planned). The engine tests load the same files.
