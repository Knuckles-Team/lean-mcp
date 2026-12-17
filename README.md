# Lean Mcp
## CLI or API | MCP

![PyPI - Version](https://img.shields.io/pypi/v/lean-mcp)
![MCP Server](https://badge.mcpx.dev?type=server 'MCP Server')
![PyPI - Downloads](https://img.shields.io/pypi/dd/lean-mcp)
![GitHub Repo stars](https://img.shields.io/github/stars/Knuckles-Team/lean-mcp)
![GitHub forks](https://img.shields.io/github/forks/Knuckles-Team/lean-mcp)
![GitHub contributors](https://img.shields.io/github/contributors/Knuckles-Team/lean-mcp)
![PyPI - License](https://img.shields.io/pypi/l/lean-mcp)
![GitHub](https://img.shields.io/github/license/Knuckles-Team/lean-mcp)
![GitHub last commit (by committer)](https://img.shields.io/github/last-commit/Knuckles-Team/lean-mcp)
![GitHub pull requests](https://img.shields.io/github/issues-pr/Knuckles-Team/lean-mcp)
![GitHub closed pull requests](https://img.shields.io/github/issues-pr-closed/Knuckles-Team/lean-mcp)
![GitHub issues](https://img.shields.io/github/issues/Knuckles-Team/lean-mcp)
![GitHub top language](https://img.shields.io/github/languages/top/Knuckles-Team/lean-mcp)
![GitHub language count](https://img.shields.io/github/languages/count/Knuckles-Team/lean-mcp)
![GitHub repo size](https://img.shields.io/github/repo-size/Knuckles-Team/lean-mcp)
![GitHub repo file count (file type)](https://img.shields.io/github/directory-file-count/Knuckles-Team/lean-mcp)
![PyPI - Wheel](https://img.shields.io/pypi/wheel/lean-mcp)
![PyPI - Implementation](https://img.shields.io/pypi/implementation/lean-mcp)

> **Documentation** — Installation, deployment, and usage are maintained in the
> [official documentation](https://knuckles-team.github.io/lean-mcp/).

---

## Overview

**Lean Mcp** is a Model Context Protocol (MCP) server for the [Lean](https://lean-lang.org) theorem prover. It checks a Lean project, file or declaration against the Lean version the project pins and returns a proof receipt, and it extracts declarations and dependency edges read by Lean itself. Built on the shared connector SDK (`scion-sdk`).

---

## Key Features

- **Proof receipts:** `checker_id`, `toolchain_version`, `declaration`, `artifact_digest`, `axioms`, `has_sorry` and `verdict`; a `sorry` fails the receipt and axioms come from `#print axioms`.
- **Declaration extraction:** theorems, definitions, structures, inductives and instances, their dependency edges and the module imports, read by Lean itself.
- **Bounded execution:** project code runs only inside a bounded subprocess with a per-call time limit, and every project path must resolve inside the workspace root.
- **Packaged content:** skills, operator and verifier prompts, and an ontology pack ship in the package.

---

## MCP

### Available MCP Tools

| MCP Tool | Description |
|----------|-------------|
| `lean_check` | Checks a project, a file or one declaration against the Lean version the project pins. Returns a proof receipt: `checker_id`, `toolchain_version`, `declaration`, `artifact_digest`, `axioms`, `has_sorry`, `verdict`. A `sorry` fails the receipt. Axioms come from `#print axioms`. |
| `lean_check_statement` | Checks a bare statement and proof artifact: the caller sends the two strings and the connector stages the generated module, so no caller writes Lean source into the workspace. Returns the same seven-field proof receipt. |
| `lean_extract` | Lists the declarations (theorem, definition, structure, inductive, instance), their dependency edges and the module imports of a project, read by Lean itself. |

### MCP Configuration Examples

#### stdio Transport (local IDEs: Cursor, Claude Desktop, VS Code)

```json
{
  "mcpServers": {
    "lean-mcp": {
      "command": "uvx",
      "args": ["--from", "lean-mcp", "lean-mcp"],
      "env": {"LEAN_WORKSPACE_ROOT": "/path/to/lean/projects"}
    }
  }
}
```

#### Streamable-HTTP Transport (networked / production)

```sh
LEAN_WORKSPACE_ROOT=/workspace lean-mcp --transport streamable-http --port 8000
```

---

## Environment Variables

| Variable | Meaning |
|---|---|
| `LEAN_WORKSPACE_ROOT` | Required. Every project path must resolve inside it. |
| `LEAN_TIMEOUT_S` | Per-call time limit in seconds. Default 600. |
| `LAKE_BIN` | The `lake` executable. Default `lake`. |
| `LEAN_TOOLCHAIN` | Optional. Limits the host to one Lean version; a project that needs another is refused with `TOOLCHAIN_MISMATCH`. Default: unset, the project's `lean-toolchain` file decides. |
| `ELAN_HOME` | Where elan keeps the installed toolchains. Passed to `lake`. |
| `XDG_CACHE_HOME`, `MATHLIB_CACHE_DIR` | Where the Mathlib binary cache is stored. Passed to `lake`. |

---

## Installation

```sh
pip install lean-mcp
```

Install `elan` on the host that runs the connector, then the toolchains. Project code runs only inside the bounded subprocess.

### Which Lean version

`lean_mcp/standard-toolchain` is the one file that names the standard Lean version (the newest stable release). The test fixtures link to it, the real-toolchain workflow and the container image install what `python -m lean_mcp.standard` prints, and `python -m lean_mcp.standard --check` exits non-zero when a newer stable release exists (a weekly workflow runs it). To move to a new release, change that file.

```sh
elan toolchain install "$(python -m lean_mcp.standard)"
```

A project is not tied to the standard: its own `lean-toolchain` file decides which installed toolchain checks it, so projects pinned to different versions run side by side. The receipt names the exact version that ran. A project whose version is not installed is refused with `TOOLCHAIN_MISSING` and the command to install it (`elan toolchain install <toolchain>`); the connector never downloads a toolchain or a package, so it works offline on what the host holds.

### Mathlib and disk

A project that depends on Mathlib needs two one-time steps on a host with network access, run in the project: `lake update` (fetches the sources) and `lake exe cache get` (fetches the prebuilt files). Until then the connector refuses the project with `DEPENDENCY_MISSING` or `DEPENDENCY_NOT_BUILT` instead of compiling Mathlib, which takes hours. With the cache in place a tiny theorem checks in seconds and rebuilds nothing. Plan the disk for (measured on Linux x86-64 with a recent Mathlib release): each recent Lean toolchain about 3.3 GB (an older one such as 4.15 about 1.2 GB), and per Mathlib project about 7.3 GB for the sources and the unpacked build output plus about 0.5 GB for the downloaded cache. The first `lake update` and `lake exe cache get` took under two minutes on a fast link; a check of one theorem afterwards takes seconds. Keep `ELAN_HOME` and the cache (`MATHLIB_CACHE_DIR`) on a large disk, not in a home directory.

---

## Documentation

Specs live under `specs/`; skills, prompts and the ontology ship in the `lean_mcp` package.

## Repository Owners

Maintained by the Knuckles Team.

## Contribute

Open an issue or a pull request on [GitHub](https://github.com/Knuckles-Team/lean-mcp). Every change carries a `Spec:` trailer; see `AGENTS.md`.
