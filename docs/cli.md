# Command line

Ping, traceroute and MTR from the shell.

```bash
icmpx                          # terminal UI (the default)
icmpx tui                      # terminal UI
icmpx gui                      # desktop UI (needs icmpx[desktop])
icmpx ping HOST [-c 4] [-i 1.0] [-s 0] [-W 1.0]
icmpx trace HOST [-m 30] [-n] [-W 1.0]
icmpx mtr HOST [-c 10] [-i 1.0] [-m 30] [-n] [-s 0] [-W 1.0]
```

## Options

| Option             | Commands               | Meaning                       | Default  |
| ------------------ | ---------------------- | ----------------------------- | -------- |
| `-c`, `--count`    | `ping`, `mtr`          | pings, or MTR rounds          | 4 and 10 |
| `-i`, `--interval` | `ping`, `mtr`          | seconds between them          | 1.0      |
| `-s`, `--size`     | `ping`, `mtr`          | payload bytes                 | 0        |
| `-W`, `--timeout`  | `ping`, `trace`, `mtr` | seconds to wait for an answer | 1.0      |
| `-m`, `--max-hops` | `trace`, `mtr`         | largest TTL                   | 30       |
| `-n`, `--no-dns`   | `trace`, `mtr`         | do not resolve hop names      | off      |

`Ctrl+C` stops early and keeps what was measured.

In a terminal, `trace` and `mtr` follow the theme, spinner and table lines saved in the terminal UI
([`f3`](terminal-ui.md)), and `ping` draws its trend in the color of the theme. A grid that does not fit the
terminal is left out. Piped output is always plain.

## ping

One line per reply. In a terminal, the trend of the latest replies stays under them.

=== "Command"

    ```bash
    icmpx ping 127.0.0.1 -c 3
    ```

=== "Output"

    ```text
    127.0.0.1 seq=1 ttl=64 rtt=0.15 ms
    127.0.0.1 seq=2 ttl=64 rtt=0.10 ms
    127.0.0.1 seq=3 ttl=64 rtt=0.21 ms
    3 sent, 3 received, 0% loss, min/avg/max/stdev = 0.10/0.15/0.21/0.04 ms
    ```

![icmpx ping in a terminal, with the trend line](assets/images/cli-ping.svg)

## trace

In a terminal, a table fills in below the prompt and stays there. Piped, it prints a line per hop.

=== "In a terminal"

    ![The icmpx trace table](assets/images/cli-trace.svg)

=== "Piped"

    ```bash
    icmpx trace 127.0.0.1 -n | cat
    ```

    ```text
     1  127.0.0.1  0.15 ms  0.04 ms  0.03 ms
    ```

## mtr

The route again and again, with loss and latency per hop. Piped, it prints the final table.

=== "In a terminal"

    ![The icmpx mtr table while it runs](assets/images/cli-mtr.svg)

=== "Piped"

    ```bash
    icmpx mtr 127.0.0.1 -c 3 -i 0.2 -n | cat
    ```

    ```text
        Host        Loss  Sent   Last    Avg   Best  Worst  StDev
     1  127.0.0.1     0%     3    0.2    0.2    0.2    0.2    0.0
    ```

## Everyday uses

Is the host up? The exit status answers, so the output can go.

```bash
icmpx ping 1.1.1.1 -c 1 > /dev/null && echo up || echo down
```

A faster ping, with a bigger payload:

=== "Command"

    ```bash
    icmpx ping 127.0.0.1 -c 4 -i 0.2 -s 56
    ```

=== "Output"

    ```text
    127.0.0.1 seq=1 ttl=64 rtt=0.11 ms
    127.0.0.1 seq=2 ttl=64 rtt=0.14 ms
    127.0.0.1 seq=3 ttl=64 rtt=0.15 ms
    127.0.0.1 seq=4 ttl=64 rtt=0.14 ms
    4 sent, 4 received, 0% loss, min/avg/max/stdev = 0.11/0.14/0.15/0.01 ms
    ```

A host that does not answer:

=== "Command"

    ```bash
    icmpx ping 192.0.2.1 -c 2 -i 0.2 -W 0.5
    ```

=== "Output"

    ```text
    192.0.2.1 seq=1 timeout
    192.0.2.1 seq=2 timeout
    2 sent, 0 received, 100% loss
    ```

Keep a route report in a file, with 100 rounds:

```bash
icmpx mtr 1.1.1.1 -c 100 > route.txt
```

## Exit status

| Command | 0 when                  |
| ------- | ----------------------- |
| `ping`  | at least one reply came |
| `trace` | the target answered     |
| `mtr`   | the target answered     |

Otherwise, and on any error, the status is 1.
