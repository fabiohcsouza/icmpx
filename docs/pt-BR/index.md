# icmpx

Ping e traceroute ICMP em Python para Linux, Windows e macOS, com linha de comando, interface de terminal e interface desktop.

=== "uv"

    ```bash
    uv add icmpx
    ```

=== "pip"

    ```bash
    pip install icmpx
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
- [Tutoriais](tutorials/monitor-hosts.md): monitorar hosts, achar um salto lento, usar os resultados em um script.
- [Linha de comando](command-line.md), [interface de terminal](terminal-ui.md) e [interface desktop](desktop-ui.md).
- [API Python](api.md): todos os nomes públicos.
