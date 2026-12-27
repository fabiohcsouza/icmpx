# Development

[Architecture](architecture.md) explains how the code is laid out and how a probe works.
[Design](https://github.com/fabiohcsouza/icmpx/blob/main/DESIGN.md) has the rules of the two interfaces.

```bash
uv sync                  # install dependencies, including the dev group
uv sync --extra desktop  # also install the desktop UI (Python 3.14 or newer)
uv run task check        # format, lint, markdown, types, security, tests
uv run task fmt          # apply formatting and fixes
uv run pytest            # tests only
uv build                 # sdist and wheel in dist/
```
