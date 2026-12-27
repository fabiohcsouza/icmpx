# Migrating from 0.1

0.2 replaces the 0.1 objects. Nothing from 0.1 is kept as an alias.

| 0.1                                                                                                     | 0.2                                         |
| ------------------------------------------------------------------------------------------------------- | ------------------------------------------- |
| `client.ping()` returns `EchoResult`                                                                    | returns `list[Reply]`                       |
| `result.reply.rtt`                                                                                      | `reply.rtt` (`None` on timeout, was `inf`)  |
| `result.request.addr`                                                                                   | `reply.target`                              |
| `result.reply.received_packet.ip_header.src_addr`                                                       | `reply.addr`                                |
| `result.error`                                                                                          | `reply.error`                               |
| `client.traceroute()` returns `TracerouteResult`                                                        | returns `list[Hop]`                         |
| `hop.probes`                                                                                            | `hop.replies`                               |
| `Client(resolve_dns_default=True)`                                                                      | `client.traceroute(host, resolve_dns=True)` |
| `AsyncClient`                                                                                           | removed; call `Client` from a thread        |
| `Client.use_socket`                                                                                     | removed                                     |
| `EchoRequest`, `EchoReply`, `ICMPPacket`, `IPHeader`, `SentPacket`, `ReceivedPacket`, `TracerouteEntry` | removed; see `Reply` and `Hop`              |
| `icmpx --bootstrap-cap`                                                                                 | removed; see [Permissions](permissions.md)  |
| `examples/mtr.py`, `examples/multiping.py`                                                              | removed; use `icmpx tui` or `icmpx gui`     |
