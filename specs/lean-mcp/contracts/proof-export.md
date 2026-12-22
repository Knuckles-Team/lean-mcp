# Proof export contract (CONN-LEAN-MCP-R010)

Provider: lean-mcp CONN-LEAN-MCP-R010
Consumer: medulla MEDULLA-DECISION-ENGINE-R652.17
Consumer: medulla MEDULLA-DECISION-ENGINE-R652.18
Consumer: medulla MEDULLA-DECISION-ENGINE-R652.20

## Wire shape

The tool `lean_export` takes `project_dir`, `file` and `declaration`. It returns `artifact_ref` (`lean-export://<export_digest>`, never a path), `export_digest` (SHA-256 of all artifact bytes, 64 lowercase hex), `export_format_version` (1), `declaration`, `statement_digest` (SHA-256 of the canonical rendering of the elaborated type, equal to the `type_digest` of `receipt.md`), `toolchain_version`, `byte_length` (artifact size with header) and `axioms` (sorted). The artifact is a 16-byte header and a payload. Bytes 0 to 3 are `PXCK`, bytes 4 to 7 the format version (unsigned 32-bit little endian), bytes 8 to 15 the payload length (unsigned 64-bit little endian). The payload is the plain-text export of the dependency closure of the one declaration. The consumer reads the bytes by digest through the resource template `lean-export://{export_digest}`.

## Refusal codes

`DECLARATION_NOT_FOUND`, `EXPORT_TOO_LARGE` (over `LEAN_EXPORT_MAX_BYTES`, default 268435456), `TOOLCHAIN_MISMATCH`, `TOOLCHAIN_MISSING`, `CHECK_TIMEOUT`, `EXPORT_NOT_FOUND` (resource read of an unknown digest). The engine maps an oversize export to `INDEPENDENT_CHECK_TOO_LARGE`, an unsupported format version to `INDEPENDENT_CHECK_FORMAT_UNSUPPORTED` and a truncated file to `INDEPENDENT_CHECK_EXPORT_INVALID`.

## Authoritative types

The header constants and the metadata are authoritative in `lean_mcp/export.py`. The engine type is `IndependentCheck` (`crates/medulla-epistemic/src/evidence.rs`) and the header reader is `crates/medulla-proof-checker/src/header.rs`.

## Test vectors

`tests/vectors/proof_export_valid.json`, `proof_export_truncated.json` and `proof_export_future_format.json` each hold `{name, hex, expect}` where `hex` is the artifact bytes. The engine tests in `crates/medulla-proof-checker/tests/limits.rs` load the same files.
