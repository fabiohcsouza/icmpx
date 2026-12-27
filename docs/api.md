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

## Client

```py
Client(timeout: float = 1.0, ttl: int = 64, source: str | None = None, privileged: bool = False)
```

One IPv4 socket, opened on first use and closed by `close()` or at the end of the `with` block.
A client is not thread-safe: use one per thread.

- `timeout`: seconds to wait for each answer.
- `ttl`: TTL of `probe` and `ping`.
- `source`: local address to send from. Windows ignores it.
- `privileged`: use a raw socket, never a ping socket.

```py
client.probe(target, *, ttl=None, timeout=None, size=0) -> Reply
client.ping(target, count=4, *, interval=1.0, timeout=None, size=0) -> list[Reply]
client.traceroute(target, *, max_hops=30, probes=3, timeout=None, size=0, resolve_dns=False) -> list[Hop]
client.hops(target, *, max_hops=30, probes=3, timeout=None, size=0, resolve_dns=False) -> Iterator[Hop]
client.close() -> None
```

`ttl` and `timeout` left as `None` use the client's own. `hops` is `traceroute` giving each hop as soon as
it is measured.

```python
from icmpx import Client

with Client(timeout=2.0) as client:
    print(client.probe("127.0.0.1"))
    for reply in client.ping("127.0.0.1", count=2, interval=0.2):
        print(reply)
    for hop in client.hops("127.0.0.1", probes=1):
        print(hop)
```

## ping

```py
ping(target, count=4, *, interval=1.0, timeout=1.0, size=0) -> list[Reply]
```

Sends `count` echo requests, one every `interval` seconds, on a socket opened for this call.

```python
from icmpx import ping

for reply in ping("127.0.0.1", count=2, interval=0.2):
    print(reply)
```

## traceroute

```py
traceroute(target, *, max_hops=30, probes=3, timeout=1.0, size=0, resolve_dns=False) -> list[Hop]
```

Probes each TTL from 1 up, `probes` times. It stops when the target answers, when an answer says the
destination is unreachable, or at `max_hops`. `resolve_dns` fills `Hop.hostname`.

```python
from icmpx import traceroute

for hop in traceroute("127.0.0.1", probes=1, resolve_dns=True):
    print(hop)
```

## probe

```py
probe(target, *, ttl=64, timeout=1.0, size=0) -> Reply
```

Sends one echo request on a socket opened for this call.

```python
from icmpx import probe

reply = probe("127.0.0.1")
print(reply.ok, reply.addr, reply.rtt)
```

## Reply

A frozen dataclass. A timeout or an ICMP error is a `Reply` too, not an exception.

| Attribute | Type              | Meaning                                                        |
| --------- | ----------------- | -------------------------------------------------------------- |
| `target`  | `str`             | address the request was sent to                                |
| `seq`     | `int`             | sequence number                                                |
| `addr`    | `str` or `None`   | who answered: the target, or a router on the way               |
| `rtt`     | `float` or `None` | round trip in ms; `None` on a timeout                          |
| `ttl`     | `int` or `None`   | TTL of the answering packet                                    |
| `type`    | `int` or `None`   | ICMP type of the answer                                        |
| `code`    | `int` or `None`   | ICMP code of the answer                                        |
| `ok`      | `bool`            | the target itself answered the echo                            |
| `timeout` | `bool`            | nothing answered                                               |
| `error`   | `str` or `None`   | `None` on an echo reply, else `timeout` or the ICMP error name |

`print(reply)` gives a line such as `127.0.0.1 seq=1 ttl=64 rtt=0.15 ms`.

## Hop

A frozen dataclass for one TTL of a route.

| Attribute  | Type                | Meaning                           |
| ---------- | ------------------- | --------------------------------- |
| `ttl`      | `int`               | the TTL probed                    |
| `replies`  | `tuple[Reply, ...]` | one per probe                     |
| `addr`     | `str` or `None`     | first address that answered       |
| `hostname` | `str` or `None`     | its name, with `resolve_dns=True` |

## Stats

Statistics over replies, in constant memory. Any answer with an `rtt` counts as received.
It is immutable: `add` returns the next value.

| Member                      | Meaning                           |
| --------------------------- | --------------------------------- |
| `add(reply)`                | the `Stats` with this reply added |
| `sent`, `received`          | counts                            |
| `loss`                      | lost requests, in percent         |
| `last`, `min`, `max`, `avg` | ms, `None` with no answer         |
| `stdev`                     | population standard deviation, ms |

```python
from icmpx import Stats, ping

stats = Stats()
for reply in ping("127.0.0.1", count=3, interval=0.2):
    stats = stats.add(reply)
print(stats.sent, stats.received, stats.loss, stats.avg)
print(stats)
```

## resolve

```py
resolve(host: str) -> str
```

The IPv4 address of `host`. Raises `socket.gaierror` when it has none.

```python
from icmpx import resolve

print(resolve("localhost"))
```

## reverse_dns

```py
reverse_dns(addr: str) -> str | None
```

The name of an address, or `None` when it has none.

```python
from icmpx import reverse_dns

print(reverse_dns("127.0.0.1"))
```

## SocketPermissionError

A `PermissionError` raised when no ICMP socket can be opened: no ping socket, and the process is not
root and lacks `CAP_NET_RAW`. See [Permissions](permissions.md).

```python
from icmpx import SocketPermissionError, probe

try:
    print(probe("127.0.0.1"))
except SocketPermissionError as error:
    print(error)
```

## Coming from 0.1

0.2 replaced the 0.1 objects. The table of old and new names is in the
[README](https://github.com/fabiohcsouza/icmpx#migrating-from-01).
