---
title: Home
description: "ICMP ping and traceroute for Python on Linux, Windows and macOS, with a command line, a terminal UI and a desktop UI."
template: home.html
home:
  buttons:
    - { label: "Get started", href: getting-started/, icon: lucide/rocket }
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
  highlights_title: "What it does"
  highlights:
    - { icon: lucide/code, title: "Python library", text: "ping, traceroute and probe return typed results; a Client reuses one socket." }
    - { icon: lucide/terminal, title: "Command line", text: "icmpx ping, trace and mtr, with plain output when piped." }
    - { icon: lucide/square-terminal, title: "Terminal UI", text: "Ping, traceroute and MTR in tabs that run side by side, with charts." }
    - { icon: lucide/monitor, title: "Desktop UI", text: "The same tools in a window. Needs Python 3.14." }
    - { icon: lucide/laptop, title: "Linux, Windows, macOS", text: "Windows needs no administrator rights." }
    - { icon: lucide/history, title: "History", text: "Settings, theme and recent runs are kept between sessions." }
  install:
    - { label: uv, command: uv add icmpx }
    - { label: pip, command: pip install icmpx }
---

## Try without installing

With [uv](https://docs.astral.sh/uv/), each command runs straight from PyPI.

```bash
uvx icmpx@latest                      # terminal UI
uvx icmpx@latest ping 1.1.1.1 -c 8
uvx icmpx@latest trace 1.1.1.1
uvx icmpx@latest mtr 1.1.1.1
uvx --python 3.14 --from 'icmpx[desktop]@latest' icmpx gui  # desktop UI
```

## Example

=== "Code"

    ```python
    import icmpx

    for reply in icmpx.ping("127.0.0.1", count=3):
        print(reply)
    ```

=== "Output"

    ```text
    127.0.0.1 seq=1 ttl=64 rtt=0.15 ms
    127.0.0.1 seq=2 ttl=64 rtt=0.10 ms
    127.0.0.1 seq=3 ttl=64 rtt=0.21 ms
    ```

## Interfaces

=== "Desktop UI"

    ![Desktop UI, dark theme: a ping to three hosts with its chart and table](assets/images/desktop-ping-dark.png)

=== "Terminal UI"

    ![Terminal UI: a ping to three hosts with its chart and table](assets/images/tui-ping-dark.svg)

=== "Command line"

    ![icmpx ping: a line per reply, the trend and the statistics](assets/images/cli-ping.svg)

## Where to go

- [Install](install.md): every system, with or without Python.
- [Getting started](getting-started.md): the three functions and `Client`.
- [Tutorials](guides/monitor-hosts.md): monitor hosts, find a slow hop, use the results in a script.
- [Command line](cli.md), [Terminal UI](terminal-ui.md) and [Desktop UI](desktop-ui.md).
- [Python API](api.md): every public name.
