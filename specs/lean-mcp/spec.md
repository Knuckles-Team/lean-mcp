# CONN-LEAN-MCP — Lean connector

Component: Lean connector
Part: conn.knowledge.lean-mcp — lean-mcp

Owner: lean-mcp.

Depends-on: [Machine-checked proof evidence](https://github.com/Knuckles-Team/medulla/blob/main/specs/decision-engine/requirements.md)

## Purpose and user stories

The connector checks Lean proofs against a pinned toolchain and returns a typed proof receipt. It checks a bare statement and proof artifact without a generated project, staging the module itself. It extracts declarations and dependency edges from a Lean project. It ships an ontology pack that extends the core ontology only.

## Why a new spec

The specs of this repository were read; none owns the Lean operations. The search `git grep -n "lean" -- specs` found nothing before this spec.

## Overlap check

Checked on 2026-12-22 against the connector repositories of the fleet by their descriptions and spec outcomes.

- `theorema-connector` reads integer sequences and mathematical objects from public collections. It checks no proof.
- `github-agent` reads repositories, files and commits. It runs no toolchain.
- `data-science-mcp` runs numeric and training jobs. It issues no proof receipt.

No other connector runs the Lean toolchain or returns a proof receipt.

## Cross-connector use cases

### CQ-1 Which proofs in a repository depend on a declaration that changed in the last release?

- Join keys: the module path of the declaration to the file path of the code record.
- OWL: :LeanModule rdfs:subClassOf core:Module.
- SHACL: every :Declaration names exactly one :LeanModule through :declaredIn.
- UQL: SELECT ?d ?m WHERE { ?d a lean:Declaration ; lean:declaredIn ?m ; lean:leanDependsOn ?changed }

### CQ-2 Which mathematical objects of a public collection have a machine-checked theorem?

- Join keys: the concept of the theorem to the concept of the mathematical object.
- OWL: :Theorem rdfs:subClassOf :Declaration, which extends core:Concept.
- SHACL: a :Theorem that names a concept names it by its address and not by its label.
- UQL: SELECT ?t ?c WHERE { ?t a lean:Theorem ; core:relatedTo ?c . ?c a core:Concept }

### CQ-3 Which claims about a trained network rest on a proof that a checker accepted?

- Join keys: the digest of the network description in the receipt to the digest in the design record.
- OWL: :Theorem rdfs:subClassOf :Declaration.
- SHACL: every accepted receipt names one declaration and one toolchain digest.
- UQL: SELECT ?t WHERE { ?t a lean:Theorem ; core:supports ?claim . ?claim a core:Claim }

## Scope and interfaces

In scope: the `lean` and `lake` calls, the receipt mapping, the bare statement and proof-artifact check, the declaration extraction, the ontology pack, and the prompts, skills and tool-use contracts of each tool. Out of scope: claim standing, evidence storage and the `formalizes` edge, which the knowledge engine owns. Server start, version files, container files and gates, which the SDK and pipelines own.

## User Scenarios & Testing

### User Story 1 - An agent machine-checks a statement (Priority: P1)

An agent holds a formal statement and needs a receipt that a checker accepted it, so that the receipt can be recorded as evidence.

**Acceptance Scenarios**:

1. **Given** a project with a finished proof, **When** the agent calls `lean_check` for the declaration, **Then** the receipt has verdict `pass`, `has_sorry` false and the axioms that `#print axioms` lists.
2. **Given** a proof with `sorry`, **When** the agent calls `lean_check`, **Then** the receipt has `has_sorry` true and verdict `fail`.
3. **Given** a project, **When** the agent calls `lean_extract`, **Then** it receives declarations, dependency edges and module imports.
4. **Given** a statement and a proof artifact with no project of the caller's, **When** the agent calls `lean_check_statement`, **Then** the receipt has the seven fields and the connector staged the generated module itself.

### Edge Cases

- A toolchain other than the pin is refused with `TOOLCHAIN_MISMATCH`.
- A run past the time limit is killed and refused with `CHECK_TIMEOUT`.
- A path outside the workspace root is refused with `PATH_OUTSIDE_WORKSPACE`.
- An empty statement or proof artifact is refused with `STATEMENT_INVALID` or `PROOF_INVALID`.

## Requirements

- **FR-001**: Check. Rows: `CONN-LEAN-MCP-R001`.
- **FR-002**: Extract. Rows: `CONN-LEAN-MCP-R002`.
- **FR-003**: Pack. Rows: `CONN-LEAN-MCP-R003`.
- **FR-004**: Surfaces. Rows: `CONN-LEAN-MCP-R004`.
- **FR-006**: Export. Rows: `CONN-LEAN-MCP-R010`.
- **FR-007**: Network check. Rows: `CONN-LEAN-MCP-R033`, `CONN-LEAN-MCP-R033.1`, `CONN-LEAN-MCP-R033.2`, `CONN-LEAN-MCP-R033.3`, `CONN-LEAN-MCP-R033.4`.
- **FR-008**: Receipt binding. Rows: `CONN-LEAN-MCP-R033.5`.
- **FR-005**: Bare check. Rows: `CONN-LEAN-MCP-R005`.

## Success Criteria

- **SC-001**: A finished proof returns verdict `pass`; a `sorry` returns verdict `fail`. Rows: `CONN-LEAN-MCP-R001`.
- **SC-004**: A network check states each claim once with its level and never calls a network correct, safe or verified. Rows: `CONN-LEAN-MCP-R033.4`.
- **SC-002**: The pack declares no term that core declares. Rows: `CONN-LEAN-MCP-R003`.
- **SC-003**: A bare statement and proof artifact return one receipt with the seven fields; a `sorry` stays a receipt with verdict `fail`. Rows: `CONN-LEAN-MCP-R005`.

## Assumptions

- The Lean toolchain is installed on the host that runs the connector.
- A project keeps its sources at the project root, so a file path maps to a module name.
- The SDK and engine contracts the rows cite are at the floors declared in `pyproject.toml`.

## Traceability

| Label | Rows | Design section | Test ID | Evidence |
|---|---|---|---|---|
| FR-001 | `CONN-LEAN-MCP-R001` | [plan.md](plan.md) | T-001 | [test-spec.md](test-spec.md) |
| FR-002 | `CONN-LEAN-MCP-R002` | [plan.md](plan.md) | T-006 | [test-spec.md](test-spec.md) |
| FR-003 | `CONN-LEAN-MCP-R003` | [plan.md](plan.md) | T-008 | [test-spec.md](test-spec.md) |
| FR-004 | `CONN-LEAN-MCP-R004` | [plan.md](plan.md) | T-009 | [test-spec.md](test-spec.md) |
| FR-005 | `CONN-LEAN-MCP-R005` | [plan.md](plan.md) | T-011 | [test-spec.md](test-spec.md) |
| FR-006 | `CONN-LEAN-MCP-R010` | [plan.md](plan.md) | T-015 | [test-spec.md](test-spec.md) |
| FR-007 | `CONN-LEAN-MCP-R033.1` | [plan.md](plan.md) | T-022 | [test-spec.md](test-spec.md) |
| FR-008 | `CONN-LEAN-MCP-R033.5` | [plan.md](plan.md) | T-011 | [test-spec.md](test-spec.md) |
