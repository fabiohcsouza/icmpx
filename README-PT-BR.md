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

Ping e traceroute ICMP para Python no Linux, Windows e macOS. Funções simples para scripts, um `Client`
para laços de medição, e uma linha de comando com interface de terminal e interface desktop.

[Documentação](https://fabiohcsouza.github.io/icmpx/pt-BR/) · [English](README.md)

![A interface desktop no tema escuro, depois de um ping](https://raw.githubusercontent.com/fabiohcsouza/icmpx/main/docs/assets/images/desktop-ping-dark.png)

## Rodar sem instalar

Com o [uv](https://docs.astral.sh/uv/), todos os comandos rodam direto do PyPI:

```bash
uvx icmpx@latest                                        # interface de terminal
uvx icmpx@latest ping 1.1.1.1 -c 4
uvx icmpx@latest trace 1.1.1.1
uvx icmpx@latest mtr 1.1.1.1
uvx --python 3.14 --from 'icmpx[desktop]@latest' icmpx gui  # interface desktop
```

## Instalação

```bash
pip install icmpx
```

A interface desktop precisa de Python 3.14 ou mais novo e do extra `desktop`:

```bash
pip install 'icmpx[desktop]'
```

Requer Python 3.11 ou mais novo.

### Sem Python

No Windows, pelo winget:

```powershell
winget install oornnery.icmpx
```

No Arch Linux, com o makepkg (`icmpx` é a interface de terminal e a linha de comando; `icmpx-gui`, a interface desktop):

```bash
curl -fsSL --create-dirs -o ~/icmpx-bin/PKGBUILD https://raw.githubusercontent.com/fabiohcsouza/icmpx/dev/packaging/aur/PKGBUILD
```

```bash
makepkg -si -D ~/icmpx-bin
```

## Exemplo

```python
import icmpx

for reply in icmpx.ping("1.1.1.1", count=3):
    print(reply)

for hop in icmpx.traceroute("1.1.1.1"):
    print(hop)

reply = icmpx.probe("1.1.1.1")
print(reply.rtt, reply.error)
```

## Documentação

[A documentação](https://fabiohcsouza.github.io/icmpx/pt-BR/) tem [todas as formas de instalar](https://fabiohcsouza.github.io/icmpx/pt-BR/install/), a [API Python](https://fabiohcsouza.github.io/icmpx/pt-BR/api/),
a [linha de comando](https://fabiohcsouza.github.io/icmpx/pt-BR/cli/), a [interface de terminal](https://fabiohcsouza.github.io/icmpx/pt-BR/terminal-ui/), a [desktop](https://fabiohcsouza.github.io/icmpx/pt-BR/desktop-ui/),
as [permissões](https://fabiohcsouza.github.io/icmpx/pt-BR/permissions/), o [desenvolvimento](https://fabiohcsouza.github.io/icmpx/pt-BR/development/) e a
[migração da 0.1](https://fabiohcsouza.github.io/icmpx/pt-BR/migration/).

## Licença

MIT. Veja [LICENSE](https://github.com/fabiohcsouza/icmpx/blob/main/LICENSE).
