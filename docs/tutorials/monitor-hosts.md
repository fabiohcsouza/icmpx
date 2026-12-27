# Monitor several hosts

Ping a list of hosts in turn and keep the statistics of each one.

## The script

One `Client` probes each host, then waits before the next round. `Stats` adds up the replies of a host.
A host that does not answer counts as loss.

```python
import time

from icmpx import Client, Stats

HOSTS = ["1.1.1.1", "8.8.8.8"]
ROUNDS = 5
INTERVAL = 1.0  # seconds between rounds

stats = {host: Stats() for host in HOSTS}
with Client() as client:
    for _ in range(ROUNDS):
        for host in HOSTS:
            reply = client.probe(host)
            stats[host] = stats[host].add(reply)
            print(f"{host:<20} {reply.error or f'{reply.rtt:.2f} ms'}")
        time.sleep(INTERVAL)

for host, result in stats.items():
    print(f"{host:<20} {result}")
```

## Run it

Save the code as `monitor.py`.

=== "uv"

    ```bash
    uv run --with icmpx python monitor.py
    ```

=== "pip"

    ```bash
    pip install icmpx
    python monitor.py
    ```

## Run until Ctrl+C

[`examples/monitor.py`](https://github.com/fabiohcsouza/icmpx/blob/main/examples/monitor.py) takes the hosts
as arguments and prints the statistics when you press Ctrl+C.

```bash
uv run python examples/monitor.py 1.1.1.1 8.8.8.8
```

## Without code

The [terminal UI](../terminal-ui.md) and the [desktop UI](../desktop-ui.md) ping several hosts at the same
time. Type them in the target field, separated by spaces.
