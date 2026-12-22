# CONN-LEAN-MCP — Implementation plan

Governing spec: [spec.md](spec.md). Rows: [requirements.md](requirements.md).

## Summary

`lean_mcp` wraps the `lake` command line in bounded subprocesses and serves three tools: `lean_check`, `lean_check_statement` and `lean_extract`.

## Technical Context

- **Language/Version**: Python 3.14 (floor 3.12); Lean 4 as an external toolchain
- **Primary Dependencies**: scion-sdk
- **Storage**: N/A; the connector stores nothing
- **Testing**: pytest with a mocked runner; one real toolchain test that skips without `lake`
- **Target Platform**: Linux containers
- **Project Type**: connector (MCP server)
- **Performance Goals**: N/A
- **Constraints**: one tool per operation; every process is a bounded subprocess
- **Scale/Scope**: 5 rows

## Constitution Check

- One owner per concept: pass. The engine owns standing; the connector owns the checker calls.
- Connectors depend on the SDK only: pass.
- No ratchets: pass.

## Project Structure

```text
lean_mcp/api_client.py  runner.py  receipt.py  lean/Extract.lean  ontology/lean.ttl
tests/  fixtures/tiny  fixtures/tiny_sorry
```

## Phase 0: Research

No unknowns. Each row names the code it touches.

## Phase 1: Design

- **Owner:** this connector owns the checker calls and the receipt mapping. The knowledge engine owns standing.
- **Cohesion:** one file starts processes (`runner.py`), one parses output (`receipt.py`), one holds the operations (`api_client.py`).
- **Dependency direction:** the connector depends on the SDK only. It never calls the engine.
- **Interface depth:** two tools hide the build, the audit and the digest behind one call each. The bare check hides the staging of the generated module behind the two strings.
- **Special cases:** a declaration check audits one name; a file or project check audits every theorem found by extraction; a bare check stages one generated module in the connector's own temporary staging, like the audit script, so no caller writes Lean source into the workspace.
- **State:** none. Each call is stateless; the only writes are the project's own build directory.
- **Environment:** `LEAN_WORKSPACE_ROOT`, `LEAN_TIMEOUT_S`, `LAKE_BIN` and `LEAN_TOOLCHAIN`; the toolchain is installed on the run host only.

### Architecture

`lean_mcp/api_client.py` holds one method per operation: `check`, `check_statement` and `extract`. `lean_mcp/runner.py` is the only code that starts a process. It runs `lake` with no shell, a minimal environment, a working directory inside `LEAN_WORKSPACE_ROOT` and a timeout. `lean_mcp/receipt.py` parses Lean output and builds the receipt. `lean_mcp/auth.py` builds the client. The SDK `Connector` serves one tool per method.

### Interfaces

Entry point `scion_sdk.connector`: `lean-mcp = "lean_mcp:connector"`.

Settings: `LEAN_WORKSPACE_ROOT` (required), `LEAN_TIMEOUT_S` (default 600), `LAKE_BIN` (default `lake`), `LEAN_TOOLCHAIN` (optional pin; the project's `lean-toolchain` file is the default pin).

Receipt: `checker_id` is `lean4`, the one value of the pinned vocabulary the consumer validates. `artifact_digest` is the sha256 digest of the checked sources and the pin files, or of the generated module source for a bare check. `axioms` is the sorted union of `#print axioms` output. `verdict` is `pass` only for a clean build with no `sorry`.
MCP tool `lean_export` → `Api.export` → `LeanRunner.toolchain_version`, `LeanRunner.run_to_file` → `lean_mcp/export.py::store_export`; the resource template `lean-export://{export_digest}` → `lean_mcp/export.py::read_export`.

MCP tool `lean_check_network` → `Api.check_network` → `lean_mcp/network_check.py::stage_network_module`, `run_claims`, `assemble_result` → `LeanRunner.run` → `build_receipt`.

## Phase 2: Task approach

`tasks.md` holds one task line per row, producer first.

## Complexity Tracking

None. The constitution check passed.

## Build contract

The repository pre-commit hooks apply: `ruff-format`, `connector-standard`, `secrets`, `tests-fast`. Each row names its proving test. No suppression and no duplicate implementation.

## Production caller chain

MCP tool `lean_check` → `lean_mcp/api_client.py::Api.check` → `lean_mcp/runner.py::LeanRunner.toolchain_version`, `LeanRunner.run` (`lake build`, `lake env lean --json`) → `lean_mcp/receipt.py::build_receipt`.

MCP tool `lean_check_statement` → `Api.check_statement` → `LeanRunner.toolchain_version`, `LeanRunner.run` (`lake env lean --json` on the staged module) → `build_receipt`.

MCP tool `lean_extract` → `Api.extract` → `Api._extract` → `LeanRunner.run` (`lake env lean --run lean/Extract.lean`).

## Cross-repo seams

- The receipt is recorded in the knowledge engine as evidence through its claim surface: `contracts/receipt.md` (provider rows `CONN-LEAN-MCP-R001` and `CONN-LEAN-MCP-R005`, consumer `MEDULLA-DECISION-ENGINE-R652.10`); the four binding fields are provided by `CONN-LEAN-MCP-R033.5` and checked by `MEDULLA-LEAN-JUSTIFICATION-R012`. The engine owns standing and the `formalizes` edge, and this connector never writes to the engine. On the seam: `checker_id` stays `lean4`, the one value of the pinned vocabulary the consumer validates, and drift is refused `PROOF_RECEIPT_INVALID`; a `sorry` travels as a receipt (`verdict fail`, `has_sorry true`), recorded as-is and never as a refusal; `LEAN_TIMEOUT_S` is the tool-level cap of every run, and the consumer's budget discipline is a separate layer above the cap.
- The proof export is read by the engine's independent checker: `contracts/proof-export.md` (provider `CONN-LEAN-MCP-R010`, consumers `MEDULLA-DECISION-ENGINE-R652.17`, `MEDULLA-DECISION-ENGINE-R652.18`, `MEDULLA-DECISION-ENGINE-R652.20`).
- The network check is recorded by the engine: `contracts/network-check.md` (providers `CONN-LEAN-MCP-R033.1` to `CONN-LEAN-MCP-R033.4`, consumers `MEDULLA-LEAN-JUSTIFICATION-R011.1`, `MEDULLA-LEAN-JUSTIFICATION-R011.2`, `MEDULLA-NETWORK-DESIGN-R001.5`, `MEDULLA-NETWORK-DESIGN-R004.1`, `MEDULLA-NETWORK-DESIGN-R004.3`).
- Seam: capability class for a built-in agent: `ARBORA-BUILTIN-R081`. Contract: [arbora-capability-class.md](contracts/arbora-capability-class.md).
