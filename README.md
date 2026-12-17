# Lean

[Pages](https://knuckles-team.github.io/lean-mcp/) | [Canopy](https://knuckles-team.github.io/architecture/#repo=lean-mcp) | [Organization](https://knuckles-team.github.io/)

[![PyPI](https://img.shields.io/pypi/v/lean-mcp)](https://pypi.org/project/lean-mcp/) [![License](https://img.shields.io/pypi/l/lean-mcp)](LICENSE) [![CI](https://github.com/Knuckles-Team/lean-mcp/actions/workflows/connector.yml/badge.svg)](https://github.com/Knuckles-Team/lean-mcp/actions/workflows/connector.yml)

Check Lean proofs in your own projects and get a proof receipt, or list the declarations and dependencies a project defines.

## What you can ask

- Does the Lean project in my analysis folder still build, and which proofs fail?
- Is this statement provable with the proof I wrote: 2 + 2 = 4 by rfl?
- List every theorem and lemma in my project and what each one depends on.

## Use it through Arbora

```bash
arbora plugin install --harness <harness>
```

`<harness>` is one of `claude-code`, `opencode`, `codex`, `grok`. Then ask your harness to find the tools: `find(intent="Lean tools")`. Arbora serves this connector as the fleet server `lean-mcp`.

If `find` does not list the tools, the connector is not enabled in your Arbora yet. Ask the operator of your Arbora to enable `lean-mcp`, or start it yourself as below.

Without Arbora, install the package and start the server yourself:

```bash
pip install lean-mcp
LEAN_WORKSPACE_ROOT=/path/to/lean-projects lean-mcp --transport stdio
```

## Example

Returns the declarations and dependency edges of the project; no file is changed.

```python
act(
    op="fleet.call",
    params={
        "server": "lean-mcp",
        "tool": "lean_extract",
        "arguments": {"project_dir": "my-project"},
    },
)
```

## Tools by purpose

3 tools; 3 only read and change nothing. The last column names every tool that changes or removes data.

| Purpose | What you can do | Tools that change or remove data |
|---|---|---|
| Check proofs | Check a whole project, one file or one declaration, or a bare statement with its proof, and get a proof receipt. | none |
| Extract declarations | List the declarations of a project and the dependency edges between them, as read by Lean itself. | none |

## Settings

| Setting | Required | What it does |
|---|---|---|
| `LEAN_WORKSPACE_ROOT` | yes | The directory that holds the Lean projects the connector may check. |
| `LEAN_TIMEOUT_S` | no | Seconds a single check may run before it is stopped. |
| `LAKE_BIN` | no | The lake executable to use; defaults to lake on the path. |
| `LEAN_TOOLCHAIN` | no | Limit checks to one Lean toolchain version. |

Transport, port, TLS profile and telemetry settings that every connector shares come from the SDK (`SCION_*` and `MCP_*`; see the scion-sdk documentation). Secrets are never written to logs.

## Development

```bash
scripts/bootstrap.sh
uv run pytest
```

Architecture and the full environment-variable reference are in [`docs/`](docs/).

## License

MIT. See [LICENSE](LICENSE).
