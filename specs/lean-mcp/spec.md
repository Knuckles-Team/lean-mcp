# CONN-LEAN-MCP — Lean connector

Component: Lean connector
Part: conn.knowledge.lean-mcp — lean-mcp

Owner: lean-mcp.

Depends-on: [Machine-checked proof evidence](https://github.com/Knuckles-Team/medulla/blob/main/specs/decision-engine/requirements.md)

## Purpose and user stories

The connector checks Lean proofs against a pinned toolchain and returns a typed proof receipt. It checks a bare statement and proof artifact without a generated project, staging the module itself. It extracts declarations and dependency edges from a Lean project. It ships an ontology pack that extends the core ontology only.

## Why a new spec

The specs of this repository were read; none owns the Lean operations. The search `git grep -n "lean" -- specs` found nothing before this spec.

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
- **FR-005**: Bare check. Rows: `CONN-LEAN-MCP-R005`.

## Success Criteria

- **SC-001**: A finished proof returns verdict `pass`; a `sorry` returns verdict `fail`. Rows: `CONN-LEAN-MCP-R001`.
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

## Cross-connector use cases

The onboarding video family follows the fleet's shared video pattern: every connector commits its own narration source and digest record, the explainer-video production skill renders it offline, and the hosting rule owned in pipelines publishes it as a release asset. The competency questions below answer the family's own surface; no cross-connector join enters the source.

### CQ-1 What does the connector video state?

- Join keys: none — the narration source joins no ontology classes; the scene content digest is the family's only identity.
- OWL: none — the family declares no properties and enters no vocabulary; the words are prose, not triples.
- SHACL: none — no shapes are declared; the bound test holds the JSON shape and the sentence ceilings instead.
- UQL: none — no graph queries exist; the surface is the README embed and the release asset.
- Source: `docs/video/script.json` — one sentence per beat; every sentence echoes a beat of this repository's README and the bound test proves the grounding.

### CQ-2 Where does the video publish and who hosts it?

- Join keys: none — publication joins no classes; the release asset URL is the stable identity.
- OWL: none — the hosting rule declares no ontology; it is a publication policy.
- SHACL: none — the release procedure gates the assets, not a graph; the bound test holds the embed vectors.
- UQL: none — no graph queries exist; consumers read the README link.
- Hosting rule: pipelines' video hosting rule (cited in prose above) — the video publishes as a release asset of the dedicated immutable `video-<version>` release; the Pages deploy carries zero video bytes.

### CQ-3 When does the video re-render?

- Join keys: none — the re-render rule keys on the scene content digest alone.
- OWL: none — the digest is a hash of the committed JSON, not an ontology record.
- SHACL: none — the digest check in the bound test is the only shape the record holds.
- UQL: none — no graph queries exist; the suite reads the record directly.
- Digest: the scene content digest recorded in `docs/video/digest.json` is the SHA-256 of the canonical JSON of the two scene sources, hashed in name order.

Cross-repo ID: PIPE-PAGES-R071 (pipelines' video hosting rule — the release-asset publication of CONN-LEAN-MCP-R008; it resolves against pipelines' main when its hosting PR merges).
