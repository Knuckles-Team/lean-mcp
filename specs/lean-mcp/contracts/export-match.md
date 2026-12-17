# Seam: the export structure matched against the checked description

Provider: lean-mcp CONN-LEAN-MCP-R035
Consumer: data-science-mcp CONN-DATA-SCIENCE-MCP-NETWORK-TRAINING-R003

## Wire shape

Request: the canonical description that was checked, `manifest_digest`, `weights_digest`, `artifact_digest` and `export_structure`: the ordered layers with operator, parameter shapes and number format, and no weight values. Response: the claim `export_matches` with `level` and two parts, `digest_equal` (`checked`) and `shapes_equal` (`proved`), or a refusal naming the first differing layer index. The response lists the weights, the runtime and the behaviour under `claims_not_made`.

## Refusal codes

`EXPORT_MISMATCH` (with `layer_index`), `DESCRIPTION_INVALID`.

## Authoritative types

Authoritative in this repository: `lean_mcp/network_check.py` (planned). The caller type is `ExportStructure` of data-science-mcp (`data_science_mcp/network_export.py`, planned).

## Test vectors

`tests/vectors/export_structure_equal.json` and `export_structure_wider_layer.json` (planned).
