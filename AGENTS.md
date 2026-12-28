# AGENTS.md

icmpx is an ICMP library with a command line (`ping`, `traceroute`, `mtr`), a
terminal UI (tuitela) and a desktop UI (pyardor).

- `icmpx/`: library and CLI. `icmpx/tui/` and `icmpx/gui/`: the two interfaces.
- `tests/`, `examples/`, `docs/` (English, `docs/pt-BR/` in Portuguese), `packaging/`.
- Layout and how a probe works: `docs/architecture.md`. Interface rules: `DESIGN.md`.

## Environment

[uv](https://docs.astral.sh/uv/) manages everything. The library and terminal UI
support Python 3.11+; the desktop UI needs 3.14+.

```bash
uv sync --extra desktop   # what the lint job installs
uv run task check         # ruff, rumdl, ty, bandit, pip-audit, pytest
uv run task fmt           # apply formatting and fixes
uv run task test          # tests only
uv run --group docs task docs   # build both sites, strict
```

On Linux, CI allows unprivileged ping sockets before the tests:

```bash
sudo sysctl -w net.ipv4.ping_group_range="0 2147483647"
```

## Conventions

- `ruff` (line length 120, complexity 10) and `ty` with every rule as error. Fix
  the code instead of disabling a check.
- A change in behaviour comes with a test, its docs in both languages and a line
  in `CHANGELOG.md`.
- `examples/*.py` and the public docstrings are run or compared by the tests.
- Tests must not touch the real user settings; `tests/conftest.py` redirects them.

## Branches and releases

Work goes to `dev` and reaches `main` by pull request. A release bumps the version
in `pyproject.toml` and `CHANGELOG.md`; the tag `vX.Y.Z` publishes to PyPI and
builds the installers.
