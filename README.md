# icmpx

[![lint](https://img.shields.io/github/actions/workflow/status/fabiohcsouza/icmpx/lint.yml?branch=main&label=lint)](https://github.com/fabiohcsouza/icmpx/actions/workflows/lint.yml)
[![test](https://img.shields.io/github/actions/workflow/status/fabiohcsouza/icmpx/test.yml?branch=main&label=test)](https://github.com/fabiohcsouza/icmpx/actions/workflows/test.yml)
[![release](https://img.shields.io/github/v/release/fabiohcsouza/icmpx)](https://github.com/fabiohcsouza/icmpx/releases/latest)
[![PyPI](https://img.shields.io/pypi/v/icmpx)](https://pypi.org/project/icmpx/)
[![Python](https://img.shields.io/pypi/pyversions/icmpx)](https://pypi.org/project/icmpx/)
[![PyPI downloads](https://img.shields.io/pypi/dm/icmpx)](https://pypistats.org/packages/icmpx)
[![Total PyPI downloads](https://static.pepy.tech/badge/icmpx)](https://pepy.tech/project/icmpx)
[![GitHub downloads](https://img.shields.io/github/downloads/fabiohcsouza/icmpx/total)](https://github.com/fabiohcsouza/icmpx/releases)
[![license](https://img.shields.io/github/license/fabiohcsouza/icmpx)](https://github.com/fabiohcsouza/icmpx/blob/main/LICENSE)

ICMP ping and traceroute for Python on Linux, Windows and macOS. Plain functions for scripts, a `Client`
for loops, and a command line with a terminal UI and a desktop UI.

[Documentation](https://fabiohcsouza.github.io/icmpx/) · [Português](https://github.com/fabiohcsouza/icmpx/blob/main/README-PT-BR.md)

![The desktop UI in the dark theme, after a ping](https://raw.githubusercontent.com/fabiohcsouza/icmpx/main/docs/assets/images/desktop-ping-dark.png)

## Run without installing

With [uv](https://docs.astral.sh/uv/), every command runs straight from PyPI:

```bash
uvx icmpx@latest                                        # terminal UI
uvx icmpx@latest ping 1.1.1.1 -c 4
uvx icmpx@latest trace 1.1.1.1
uvx icmpx@latest mtr 1.1.1.1
uvx --python 3.14 --from 'icmpx[desktop]@latest' icmpx gui  # desktop UI
```

## Install

```bash
pip install icmpx
```

The desktop UI needs Python 3.14 or newer and the `desktop` extra:

```bash
pip install 'icmpx[desktop]'
```

Requires Python 3.11 or newer.

### Without Python

On Windows, with winget:

```powershell
winget install oornnery.icmpx
```

On Arch Linux, with makepkg (`icmpx` is the terminal UI and the command line, `icmpx-gui` the desktop UI):

```bash
curl -fsSL --create-dirs -o ~/icmpx-bin/PKGBUILD https://raw.githubusercontent.com/fabiohcsouza/icmpx/dev/packaging/aur/PKGBUILD
```

```bash
makepkg -si -D ~/icmpx-bin
```

## Example

```python
import icmpx

for reply in icmpx.ping("1.1.1.1", count=3):
    print(reply)

for hop in icmpx.traceroute("1.1.1.1"):
    print(hop)

reply = icmpx.probe("1.1.1.1")
print(reply.rtt, reply.error)
```

## Documentation

[The documentation](https://fabiohcsouza.github.io/icmpx/) has [every way to install](https://fabiohcsouza.github.io/icmpx/install/), the [Python API](https://fabiohcsouza.github.io/icmpx/api/),
the [command line](https://fabiohcsouza.github.io/icmpx/cli/), the [terminal UI](https://fabiohcsouza.github.io/icmpx/terminal-ui/), the [desktop UI](https://fabiohcsouza.github.io/icmpx/desktop-ui/),
[permissions](https://fabiohcsouza.github.io/icmpx/permissions/), [development](https://fabiohcsouza.github.io/icmpx/development/) and
[migrating from 0.1](https://fabiohcsouza.github.io/icmpx/migration/).

## License

MIT. See [LICENSE](https://github.com/fabiohcsouza/icmpx/blob/main/LICENSE).
