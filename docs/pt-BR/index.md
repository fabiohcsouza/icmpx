---
title: Início
description: "Ping e traceroute ICMP em Python para Linux, Windows e macOS, com linha de comando, interface de terminal e interface desktop."
template: home.html
home:
  buttons:
    - { label: "Começar", href: getting-started/, icon: lucide/rocket }
    - { label: "API", href: api/, icon: lucide/code }
    - { label: GitHub, href: "https://github.com/fabiohcsouza/icmpx", icon: fontawesome/brands/github }
  terminal:
    - "$ uvx icmpx ping 127.0.0.1 -c 8"
    - "127.0.0.1 seq=1 ttl=64 rtt=0.50 ms"
    - "127.0.0.1 seq=2 ttl=64 rtt=0.19 ms"
    - "127.0.0.1 seq=3 ttl=64 rtt=0.19 ms"
    - "127.0.0.1 seq=4 ttl=64 rtt=0.18 ms"
    - "127.0.0.1 seq=5 ttl=64 rtt=0.23 ms"
    - "127.0.0.1 seq=6 ttl=64 rtt=0.20 ms"
    - "127.0.0.1 seq=7 ttl=64 rtt=0.17 ms"
    - "127.0.0.1 seq=8 ttl=64 rtt=0.16 ms"
    - "Trend  █▄▄▃▄▄▃▃"
    - "8 sent, 8 received, 0% loss,"
    - "min/avg/max/stdev = 0.16/0.23/0.50/0.10 ms"
  highlights_title: "O que faz"
  highlights:
    - { icon: lucide/code, title: "Biblioteca Python", text: "ping, traceroute e probe devolvem resultados tipados; um Client reusa o socket." }
    - { icon: lucide/terminal, title: "Linha de comando", text: "icmpx ping, trace e mtr, com saída simples quando vai para um pipe." }
    - { icon: lucide/square-terminal, title: "Interface de terminal", text: "Ping, traceroute e MTR em abas que rodam lado a lado, com gráficos." }
    - { icon: lucide/monitor, title: "Interface desktop", text: "As mesmas ferramentas em uma janela. Precisa de Python 3.14." }
    - { icon: lucide/laptop, title: "Linux, Windows, macOS", text: "No Windows não é preciso ser administrador." }
    - { icon: lucide/history, title: "Histórico", text: "Configurações, tema e execuções recentes ficam guardados." }
  install:
    - { label: uv, command: uv add icmpx }
    - { label: pip, command: pip install icmpx }
---

## Testar sem instalar

Com o [uv](https://docs.astral.sh/uv/), cada comando roda direto do PyPI.

```bash
uvx icmpx@latest                      # interface de terminal
uvx icmpx@latest ping 1.1.1.1 -c 8
uvx icmpx@latest trace 1.1.1.1
uvx icmpx@latest mtr 1.1.1.1
uvx --python 3.14 --from 'icmpx[desktop]@latest' icmpx gui  # interface desktop
```

## Exemplo

=== "Código"

    ```python
    import icmpx

    for reply in icmpx.ping("127.0.0.1", count=3):
        print(reply)
    ```

=== "Saída"

    ```text
    127.0.0.1 seq=1 ttl=64 rtt=0.15 ms
    127.0.0.1 seq=2 ttl=64 rtt=0.10 ms
    127.0.0.1 seq=3 ttl=64 rtt=0.21 ms
    ```

## Interfaces

=== "Desktop"

    ![Interface desktop, tema escuro: ping em três hosts com gráfico e tabela](assets/images/desktop-ping-dark.png)

=== "Terminal"

    ![Interface de terminal: ping em três hosts com gráfico e tabela](assets/images/tui-ping-dark.svg)

=== "Linha de comando"

    ![icmpx ping: uma linha por resposta, a tendência e as estatísticas](assets/images/cli-ping.svg)

## Para onde ir

- [Instalação](install.md): todos os sistemas, com ou sem Python.
- [Começando](getting-started.md): as três funções e o `Client`.
- [Tutoriais](guides/monitor-hosts.md): monitorar hosts, achar um salto lento, usar os resultados em um script.
- [Linha de comando](cli.md), [interface de terminal](terminal-ui.md) e [interface desktop](desktop-ui.md).
- [API Python](api.md): todos os nomes públicos.
