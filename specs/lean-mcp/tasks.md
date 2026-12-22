# CONN-LEAN-MCP — Tasks

- [ ] T001 [US1] CONN-LEAN-MCP-R001 Check
- [ ] T002 [US1] CONN-LEAN-MCP-R002 Extract
- [ ] T003 [US1] CONN-LEAN-MCP-R003 Pack
- [ ] T004 [US1] CONN-LEAN-MCP-R004 Surfaces
- [ ] T005 [US1] CONN-LEAN-MCP-R005 Bare check
- [x] T006 [US1] CONN-LEAN-MCP-R006 Serve the scion-sdk 0.16 line: move the pin, relock, and bind the test.
- [ ] T005 [US2] CONN-LEAN-MCP-R033.5 A receipt carries the toolchain digest, the type digest and the run id
- [ ] T006 [US2] CONN-LEAN-MCP-R010 Export one checked theorem with its dependencies
- [ ] T007 [US3] CONN-LEAN-MCP-R033 The network check (rollup)
- [ ] T008 [US3] CONN-LEAN-MCP-R033.1 The description is validated and staged as data, never as caller source
- [ ] T009 [US3] CONN-LEAN-MCP-R033.2 Shape, parameter count and memory are proved about the description
- [ ] T010 [US3] CONN-LEAN-MCP-R033.3 Operator support is checked against the device and against the checker
- [ ] T011 [US3] CONN-LEAN-MCP-R033.4 The result assembles each claim once, with its level, and keeps finished claims when one is late
- [ ] T012 [US1] CONN-LEAN-MCP-R034 Rename the connector.
  - Files: `pyproject.toml`, `lean_mcp` (moved to `lean_connector`), new: `tests/test_name.py`.
  - Outcome: The test must read the package, the entry point, the documents and the skills.
  - Refusal triggers: n/a: the row states no refusal.
  - Accept: `pytest tests/test_name.py::test_every_place_gives_the_one_name -q`.
