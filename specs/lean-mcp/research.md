# CONN-LEAN-MCP — Research

## Decisions

- D-1: Verdict on the neural-network proof framework: use it as a pinned library, inside one isolated verification environment, only for output bounds and roundoff. Use its trust vocabulary (proved, checked, tested, assumed, trusted) as inspiration for every claim. The contract with the engine is ours: a network description in and a result with a receipt per claim out. Replacing the framework changes no other repository.
- D-2: The first slice needs only natural-number arithmetic over the description (shape chaining, parameter count, memory bytes). Plain Lean states and checks it. The first deliverable therefore does not wait for the framework or for the mathematics library.
- D-3: The framework is young and moves fast. It was first released in May 2026, it has seven releases up to the date of this change, and one author wrote about nine in ten of its commits. It is MIT licensed. The environment pins it by commit digest and an upgrade is a new pin with a re-run of the vectors.
- D-4: A successful check means a well-formed description and a stated bound, never a correct model. The framework separates proved, checked, tested, assumed and trusted. Accelerator kernels, the tensor library and the translation from the training language are trusted. The connector keeps the same words and adds a fixed `claims_not_made` list.
- D-5: The framework imports only static shapes and refuses quantised operators, recurrence and attention at import. The connector therefore states no bound or roundoff claim for those, and says why (`METHOD_NOT_APPLICABLE`).
- D-6: The framework needs the toolchain version 4.37.0 with a matching mathematics library. The standard toolchain of the connector is the newest stable one. Side-by-side toolchains are the reason both coexist; the receipt names the exact version that ran.
- D-7: A check runs project and template code during elaboration. Each claim runs as its own process under resource limits with no network (R030.2), and the cache keeps the check usable offline (R030.1).

## Grounding

- Entry point: `lean_mcp/api_client.py` (`Api.check`, `Api.check_statement`) and `lean_mcp/runner.py:58` (`LeanRunner.from_env`).
- Staging: `CONN-LEAN-MCP-R005` (`lean_check_statement`) is the model for staging a generated module.
- Receipt: `lean_mcp/receipt.py` and `CONN-LEAN-MCP-R001`; `specs/lean-mcp/contracts/receipt.md`.
- Consumer rows: MEDULLA-LEAN-JUSTIFICATION-R009.1 and MEDULLA-LEAN-JUSTIFICATION-R009.2 (medulla), CONN-DATA-SCIENCE-MCP-NETWORK-TRAINING-R003 (data-science-mcp).
- Parallel rows not yet on main: R007 (standard version), R008 (side-by-side toolchains), R009 (dependency preflight) and R010 (`lean_export`), filed by a parallel change.
- Cross-repo rows: MEDULLA-NETWORK-DESIGN-R001.9 (the engine that calls the check).

## Assumptions

- A-1: Plain Lean can state and check the structural claims for the first-slice blocks. Status: decided D-2. Decision: R033.2 depends on no library.
- A-2: The framework environment can be built offline after one preparation. Status: decided D-7. Decision: R030.1 prepares it and a cold cache refuses with `CACHE_MISS`.
- A-3: The device profile supplies the operator list. Status: decided D-5. Decision: an absent list refuses `DESCRIPTION_INVALID`.

## Gap sweep

- crud: n/a: the connector stores nothing; staged modules and exports are removed or content-addressed
- consumers: CONN-LEAN-MCP-R033
- config: CONN-LEAN-MCP-R030.2
- docs: n/a: the spec documents the change
- observability: n/a: the SDK serves the trace of each tool call
- security-privacy: CONN-LEAN-MCP-R030.2
- performance: CONN-LEAN-MCP-R033.2
- deploy: CONN-LEAN-MCP-R030.1
- non-goals: n/a: the engine records claims, training and deployment belong to other owners

## Contradictions

- same-repo: none found
- cross-repo-index: none found; rows R007 to R010 are filed by a parallel change and cited in prose until they land
- constitution: C-1 below
- ecosystem-boundaries: C-2 below
- C-1: Constitution R-II asks one tool per API operation, and `lean_check_network` serves several claims. Resolution: decided D-4; one operation checks one description, and each claim is a field of its result.
- C-2: The medulla boundary says the engine never runs a prover, and the engine also wants an independent re-check. The connector owns every `lean` and `lake` process; the engine re-check runs a different checker on the export. Resolution: decided D-1; the export tool of the parallel change is the only seam.

## Alternatives

- Link the framework as a dependency of the connector's own package. Rejected: it pins a toolchain pair that the standard toolchain does not use, and it changes weekly.
- Use only the framework and skip plain Lean. Rejected: the first slice needs integer arithmetic only, and the framework would delay it and widen what must be trusted.
- Bound producers outside Lean (solver-based or relaxation-based) with no Lean check of their certificates. Rejected: an untrusted producer's output counts only after a Lean check.
- Certificate producers outside Lean with a Lean-side certificate checker. Kept for later: it scales to larger networks, and it needs a checker for the certificate format that this spec does not yet define.
- Another proof assistant. Rejected: the engine and the connector already speak the Lean receipt.
- Property tests only. Rejected: they give the level `tested`, which the connector reports but never as a proof.

## Review

- Author: the verified-networks specification agent
- Reviewer: an independent adversarial reviewer, a fresh agent that saw only the specs (run 2026-12-17)
- R-1: A result could read as a proof about the device or the weights. Closed by: CONN-LEAN-MCP-R033.5
- R-2: A bound could be stated for a network outside the method. Closed by: CONN-LEAN-MCP-R033.4
- R-3: A late claim could hide finished claims. Closed by: CONN-LEAN-MCP-R033.6
- R-4: An elaboration could exhaust the host. Closed by: CONN-LEAN-MCP-R030.2
- R-5: A bound claim can be read as a claim about weights. Closed by: CONN-LEAN-MCP-R033.4
- R-6: An export match can rest on a structure the caller invented. Closed by: CONN-LEAN-MCP-R035
