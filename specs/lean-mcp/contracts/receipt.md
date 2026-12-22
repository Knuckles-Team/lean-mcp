# Receipt contract (CONN-LEAN-MCP-R001, CONN-LEAN-MCP-R005)

Provider: lean-mcp CONN-LEAN-MCP-R001
Provider: lean-mcp CONN-LEAN-MCP-R033.5
Consumer: medulla MEDULLA-LEAN-JUSTIFICATION-R012
Provider: lean-mcp CONN-LEAN-MCP-R005
Consumer: medulla MEDULLA-DECISION-ENGINE-R652.10

## Wire shape

The receipt that `lean_check` and `lean_check_statement` return has eleven fields (the seven below and the four of the table after it). The knowledge engine records it as proof evidence on a claim.

| Field | Type | Meaning |
|---|---|---|
| `checker_id` | string | `lean4`. The pinned vocabulary is `{"lean4"}`; the consumer validates it and refuses drift such as `lean4-kernel` with `PROOF_RECEIPT_INVALID`. |
| `toolchain_version` | string | The installed Lean version |
| `declaration` | string | The declaration, the module, or the project name; `bare_check_statement` for a bare check |
| `artifact_digest` | string | SHA-256 of the checked sources and pin files, or of the generated module source for a bare check; 64 lower-case hex characters |
| `axioms` | list of string | Sorted axioms that `#print axioms` reports |
| `has_sorry` | boolean | True when a proof holds an unfinished step |
| `verdict` | string | `pass` or `fail` |

## Bare check

`lean_check_statement` takes a statement and a proof artifact directly. The connector stages the generated module in its own temporary staging; the caller never writes Lean source. `declaration` is the generated theorem `bare_check_statement` and `artifact_digest` is the SHA-256 of the generated module source. A `sorry` travels as a receipt (`verdict fail`, `has_sorry true`), is recorded as-is by the consumer and never counts as proven; it is not a refusal.

Four fields bind the receipt to a job (CONN-LEAN-MCP-R033.5).

| Field | Type | Meaning |
|---|---|---|
| `toolchain_digest` | string | Lowercase-hex SHA-256 of the trimmed bare `toolchain_version` (`4.37.1` for the pinned release), never of the full version text |
| `statement_digest` | string | The `statement_digest` argument of the call, empty when none is given |
| `type_digest` | string | Lowercase-hex SHA-256 of the canonical rendering of the declaration's elaborated type |
| `checker_run_id` | string | `lean4-` and 32 lowercase hex characters, new for each call |

## Refusal codes

`PROJECT_NOT_FOUND`, `PATH_OUTSIDE_WORKSPACE`, `TOOLCHAIN_MISMATCH`, `TOOLCHAIN_MISSING`, `CHECK_TIMEOUT`, `DECLARATION_NEEDS_FILE`, `DECLARATION_INVALID`, `FILE_NOT_FOUND`, `TOO_MANY_DECLARATIONS`. The bare check adds `STATEMENT_INVALID` and `PROOF_INVALID`. A refusal returns no receipt.

## Authoritative types

- Receipt: an object with exactly the seven fields of the wire shape; `verdict` is `pass` or `fail`; `artifact_digest` is 64 lower-case hex characters; `axioms` is a sorted list of strings; `has_sorry` is a boolean.
- Generated declaration: the theorem `bare_check_statement`, which the connector stages for a bare check.
- Refusal: an error whose message starts with a stable code; a refusal returns no receipt.

## Test vectors

| Input | Expected |
|---|---|
| A clean proof with the standard axioms | `verdict: pass`, `has_sorry: false`, `axioms: ["Classical.choice", "Quot.sound", "propext"]`, `checker_id: "lean4"` |
| A proof holding `sorry` | `verdict: fail`, `has_sorry: true`, `axioms` contains `sorryAx` |
| An empty statement or proof artifact | No receipt; refusal `STATEMENT_INVALID` or `PROOF_INVALID` |

Proving tests: `tests/test_check.py` and `tests/test_bare_check.py`.

## Time bound

`LEAN_TIMEOUT_S` is the tool-level cap of every `lean` and `lake` run: a run past it is killed and refused with `CHECK_TIMEOUT`. A caller's own budget discipline is a separate layer above this cap.
