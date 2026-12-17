# Lean toolchains, Mathlib and disk

## Settings

| Setting | Meaning |
|---|---|
| `LEAN_WORKSPACE_ROOT` | Required. Every project path must resolve inside it; a path that leaves it is refused with `PATH_OUTSIDE_WORKSPACE`. |
| `LEAN_TIMEOUT_S` | Per-call time limit in seconds. Default 600. A run that exceeds it is killed (the whole process group) and refused with `CHECK_TIMEOUT`. |
| `LAKE_BIN` | The `lake` executable. Default `lake`. |
| `LEAN_TOOLCHAIN` | Optional. Limits the host to one Lean version; a project that needs another is refused with `TOOLCHAIN_MISMATCH`. Default: unset, the project's `lean-toolchain` file decides. |
| `ELAN_HOME` | Where elan keeps the installed toolchains (default `~/.elan`). Passed to `lake`. |
| `XDG_CACHE_HOME`, `MATHLIB_CACHE_DIR` | Where the Mathlib binary cache is stored. Passed to `lake`. |

Project code runs only inside a bounded subprocess. It receives only `PATH`, `HOME`, `LANG`, `TMPDIR` and the elan and cache variables above, not the rest of the server environment.

## Installing Lean

Install `elan` on the host that runs the connector, then the toolchains.

`lean_mcp/standard-toolchain` is the one file that names the standard Lean version (the newest stable release). The test fixtures link to it, the real-toolchain workflow installs what `python -m lean_mcp.standard` prints, and `python -m lean_mcp.standard --check` exits non-zero when a newer stable release exists (a weekly workflow runs it). To move to a new release, change that file.

```sh
elan toolchain install "$(python -m lean_mcp.standard)"
```

A project is not tied to the standard: its own `lean-toolchain` file decides which installed toolchain checks it, so projects pinned to different versions run side by side. The receipt names the exact version that ran. A project whose version is not installed is refused with `TOOLCHAIN_MISSING` and the command to install it (`elan toolchain install <toolchain>`). The connector never downloads a toolchain or a package, so it works offline on what the host holds.

## Mathlib and disk

A project that depends on Mathlib needs two one-time steps on a host with network access, run in the project:

```sh
lake update          # fetches the sources
lake exe cache get   # fetches the prebuilt files
```

Until then the connector refuses the project with `DEPENDENCY_MISSING` or `DEPENDENCY_NOT_BUILT` instead of compiling Mathlib, which takes hours. With the cache in place a tiny theorem checks in seconds and rebuilds nothing.

Plan the disk for (measured on Linux x86-64 with a recent Mathlib release):

- each recent Lean toolchain about 3.3 GB (an older one such as 4.15 about 1.2 GB);
- per Mathlib project about 7.3 GB for the sources and the unpacked build output, plus about 0.5 GB for the downloaded cache.

The first `lake update` and `lake exe cache get` took under two minutes on a fast link. Keep `ELAN_HOME` and the cache (`MATHLIB_CACHE_DIR`) on a large disk, not in a home directory.
