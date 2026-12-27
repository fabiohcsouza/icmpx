# Getting started

Send echo requests from Python and read the answers.

## Three functions

Each one opens its own socket and closes it when it returns.

```python
import icmpx

for reply in icmpx.ping("1.1.1.1", count=3):
    print(reply)

for hop in icmpx.traceroute("1.1.1.1"):
    print(hop)

reply = icmpx.probe("1.1.1.1")
print(reply.rtt, reply.error)
```

- `ping` sends `count` requests, one every `interval` seconds, and returns a list of `Reply`.
- `traceroute` returns a list of `Hop`, one per TTL, up to the target.
- `probe` sends one request and returns one `Reply`.

## Keep the socket open

For several calls, use `Client`. It keeps one socket open until the `with` block ends.

```python
from icmpx import Client, Stats

with Client(timeout=2.0) as client:
    stats = Stats()
    for reply in client.ping("8.8.8.8", count=5, interval=0.5):
        stats = stats.add(reply)
    print(stats)
```

`Stats` is immutable: `add` returns the next value. A `Client` is not thread-safe, so use one per thread.

## Timeouts and errors

A timeout or an ICMP error is a normal `Reply`. Check `ok` and `error`.

```python
from icmpx import probe

reply = probe("127.0.0.1", timeout=0.5)
if reply.ok:
    print(f"{reply.addr} answered in {reply.rtt:.2f} ms")
else:
    print(f"no echo: {reply.error}")
```

Exceptions are for what stops a probe from being sent:

| Exception               | When                                                            |
| ----------------------- | --------------------------------------------------------------- |
| `SocketPermissionError` | no ICMP socket can be opened: see [Permissions](permissions.md) |
| `socket.gaierror`       | the name does not resolve to an IPv4 address                    |
| `OSError`               | the system cannot send, for instance with no route              |
| `ValueError`            | `ttl` or `size` is out of range                                 |

## More

The [`examples/`](https://github.com/fabiohcsouza/icmpx/tree/main/examples) folder has runnable scripts.

```bash
uv run python examples/monitor.py 1.1.1.1 8.8.8.8
```
