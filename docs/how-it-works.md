# Architecture

How icmpx is built, from the socket to the screen.

One class, `Client`, sends ICMP echo requests and waits for the answers. The functions `ping`, `traceroute`
and `probe`, the command line, the terminal UI and the desktop UI all use it.

| Path                 | What it does                                                             |
| -------------------- | ------------------------------------------------------------------------ |
| `icmpx/_client.py`   | `Client`, the three functions, name lookups, requests and answers        |
| `icmpx/_windows.py`  | the same echo through the Windows ICMP API                               |
| `icmpx/_models.py`   | `Reply`, `Hop` and `Stats`: immutable results, no network code           |
| `icmpx/__main__.py`  | the `icmpx` command and its options                                      |
| `icmpx/_mtr.py`      | the MTR rounds of the command line and its plain table                   |
| `icmpx/_live.py`     | the tables that `trace` and `mtr` draw in a terminal                     |
| `icmpx/tui/`         | the terminal UI                                                          |
| `icmpx/gui/`         | the desktop UI, with the `desktop` extra                                 |
| `packaging/`         | the Windows installer, the AppImage and the portable folders             |

`import icmpx` loads only the library.

```text
your script           --+
command line          --+
terminal UI           --+--> Client --+--> ICMP socket (Linux, macOS)
desktop UI            --+             +--> Windows ICMP API
```

## One probe

A probe is one request and its answer. Ping, traceroute and MTR are all made of probes.

1. `Client` sets the TTL and sends an echo request with a sequence number.
2. The target answers with an echo reply, or a router answers with an ICMP error, or nothing arrives in time.
3. The result is a `Reply`: with `ok` true, with an `error`, or with `rtt` set to `None`.

`rtt` is measured with a monotonic clock, from just before the send to just after the answer is read.
An answer to another request is ignored, and the wait goes on with the time that is left.

## Which socket

| System       | Way in            | Needs                  | How an answer is matched                             |
| ------------ | ----------------- | ---------------------- | ---------------------------------------------------- |
| Linux        | ping socket       | an allowed group       | the kernel delivers only this socket's answers       |
| macOS        | ping socket       | nothing                | checksum, address, identifier and sequence number    |
| Linux, macOS | raw socket        | root or `CAP_NET_RAW`  | checksum, address, identifier and sequence number    |
| Windows      | system ICMP API   | nothing                | the system matches it and returns a status           |

The raw socket is used when the ping socket is closed, or with `privileged=True`.
See [Permissions](permissions.md).

## Traceroute and MTR

Every router lowers the TTL by one. The one that brings it to zero drops the packet and answers
"time exceeded", which gives away its address. Traceroute sends probes with TTL 1, 2, 3 and so on.

It ends when the target answers, when an answer says the destination is unreachable, or at `max_hops`.
MTR repeats that path, one probe per hop in each round, and keeps a `Stats` per hop. `Stats` holds only
counters and sums, so a long run uses the same memory.

```text
Client -- TTL 1 --> router 1     time exceeded
Client -- TTL 2 --> router 2     time exceeded
Client -- TTL 3 --> target       echo reply
```

## The two UIs

Each tab runs its tool in a background thread, so the screen never waits for the network.

- Jobs (`jobs.py`) probe, give a result and wait for the next round. Stop ends the wait at once.
- State (`state.py`) holds the tabs, the settings and the history. Results from an earlier start are dropped.
- Views (`tui/view.py`, `gui/tab.py`) draw the state.
- A ping to several hosts sends to all of them at the same time, so one silent host does not delay the others.

The repository has the same page [with diagrams](https://github.com/fabiohcsouza/icmpx/blob/dev/docs/architecture.md).
