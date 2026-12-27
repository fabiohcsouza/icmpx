# icmpx

ICMP ping and traceroute for Python on Linux, Windows and macOS, with a command line, a terminal UI and a desktop UI.

=== "uv"

    ```bash
    uv add icmpx
    ```

=== "pip"

    ```bash
    pip install icmpx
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
- [Tutorials](tutorials/monitor-hosts.md): monitor hosts, find a slow hop, use the results in a script.
- [Command line](command-line.md), [Terminal UI](terminal-ui.md) and [Desktop UI](desktop-ui.md).
- [Python API](api.md): every public name.
