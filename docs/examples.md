# Example scripts

Three scripts from the repository. Each takes the host as an argument.

## Ping a host

Prints each reply of three requests.

```bash
uv run python examples/ping.py 1.1.1.1
```

```python title="examples/ping.py"
"""Ping one host and print each reply."""

import sys

from icmpx import Client


def main(host: str) -> None:
    with Client() as client:
        for reply in client.ping(host, count=3):
            print(reply)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "1.1.1.1")
```

## Trace the route

Prints each hop as it is measured.

```bash
uv run python examples/traceroute.py 1.1.1.1
```

```python title="examples/traceroute.py"
"""Trace the route to one host and print each hop."""

import sys

from icmpx import Client


def main(host: str) -> None:
    with Client() as client:
        for hop in client.traceroute(host, resolve_dns=True):
            print(hop)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "1.1.1.1")
```

## Monitor several hosts

Runs until `Ctrl+C`, then prints the statistics of each host.

```bash
uv run python examples/monitor.py 1.1.1.1
```

```python title="examples/monitor.py"
"""Ping several hosts in turn until Ctrl+C, then print the statistics of each."""

import sys
import time

from icmpx import Client, Stats

INTERVAL = 1.0  # seconds between rounds


def main(hosts: list[str]) -> None:
    stats = dict.fromkeys(hosts, Stats())
    with Client() as client:
        try:
            while True:
                for host in hosts:
                    reply = client.probe(host)
                    stats[host] = stats[host].add(reply)
                    print(f"{host:<20} {reply.error or f'{reply.rtt:.2f} ms'}")
                time.sleep(INTERVAL)
        except KeyboardInterrupt:
            print()
    for host, result in stats.items():
        print(f"{host:<20} {result}")


if __name__ == "__main__":
    main(sys.argv[1:] or ["1.1.1.1", "8.8.8.8"])
```
