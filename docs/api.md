# Python API

Every name that `import icmpx` gives you.

| Name                                              | What it is                 |
| ------------------------------------------------- | -------------------------- |
| [`Client`](#client)                               | ICMP echo over one socket  |
| [`ping`](#ping)                                   | several requests to a host |
| [`traceroute`](#traceroute)                       | the route to a host        |
| [`probe`](#probe)                                 | one request                |
| [`Reply`](#reply)                                 | the answer to one request  |
| [`Hop`](#hop)                                     | one TTL of a route         |
| [`Stats`](#stats)                                 | running statistics         |
| [`resolve`](#resolve)                             | host name to IPv4 address  |
| [`reverse_dns`](#reverse_dns)                     | address to name            |
| [`SocketPermissionError`](#socketpermissionerror) | no socket can be opened    |

Times are `timeout` and `interval` in seconds and `rtt` in milliseconds. `size` is the payload in bytes,
from 0 to 65499. `ttl` goes from 1 to 255. A value out of range raises `ValueError`.

## How to use it

Start with the functions: `ping`, `traceroute` and `probe` open a socket, do the work and close it. Use
[`Client`](#client) when you send many requests. Every answer is a value: a timeout is a `Reply` with `ok`
false, not an exception.

### Is the host up?

```python
from icmpx import probe

reply = probe("1.1.1.1", timeout=2.0)
print("up" if reply.ok else f"down: {reply.error}")
```

### Loss and latency

```python
from icmpx import Stats, ping

stats = Stats()
for reply in ping("1.1.1.1", count=5, interval=0.2):
    stats = stats.add(reply)
print(f"{stats.loss:.0f}% loss, {stats.avg:.1f} ms average")
```

### Who is on the way

`hops` gives each hop as soon as it is measured.

```python
from icmpx import Client

with Client() as client:
    for hop in client.hops("1.1.1.1", resolve_dns=True):
        times = [f"{r.rtt:.1f}" if r.rtt is not None else "*" for r in hop.replies]
        print(hop.ttl, hop.addr or "*", hop.hostname or "", *times)
```

### Many hosts at once

One thread per host. Each call opens its own socket.

```python
from concurrent.futures import ThreadPoolExecutor

from icmpx import probe

hosts = ["1.1.1.1", "8.8.8.8"]
with ThreadPoolExecutor() as pool:
    for host, reply in zip(hosts, pool.map(probe, hosts)):
        print(host, reply.rtt, reply.error)
```

### In async code

Run the call in a thread, so the event loop stays free.

```python
import asyncio

from icmpx import ping


async def main() -> None:
    replies = await asyncio.to_thread(ping, "1.1.1.1", 3, interval=0.2)
    print(sum(r.ok for r in replies), "answers")


asyncio.run(main())
```

## Client

::: icmpx.Client

## ping

::: icmpx.ping

## traceroute

::: icmpx.traceroute

## probe

::: icmpx.probe

## Reply

::: icmpx.Reply

## Hop

::: icmpx.Hop

## Stats

::: icmpx.Stats

## resolve

::: icmpx.resolve

## reverse_dns

::: icmpx.reverse_dns

## SocketPermissionError

::: icmpx.SocketPermissionError

## Coming from 0.1

0.2 replaced the 0.1 objects. The table of old and new names is in the
[migration page](migration.md).
