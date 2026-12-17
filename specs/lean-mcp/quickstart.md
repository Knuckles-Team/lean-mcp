# CONN-LEAN-MCP — Quickstart

The shortest path that shows the network check working is the served test of the structural claims.

1. Prepare the default toolchain once with the tool `lean_prepare_toolchain`.
2. Run `pytest tests/test_network_check.py::test_structural_claims_of_a_small_perceptron_are_proved_with_receipts`.
3. Read the result: three claims at the level `proved`, each with a receipt, and the fixed list `claims_not_made`.
4. Run `pytest tests/test_network_check_framework.py::test_missing_framework_toolchain_lists_bound_claims_as_not_stated` to see the bound claims listed as not stated when the optional environment is absent.
