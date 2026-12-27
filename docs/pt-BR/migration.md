# Migração da 0.1

A 0.2 substitui os objetos da 0.1. Nada da 0.1 foi mantido como alias.

| 0.1                                                                                                     | 0.2                                              |
| ------------------------------------------------------------------------------------------------------- | ------------------------------------------------ |
| `client.ping()` devolve `EchoResult`                                                                    | devolve `list[Reply]`                            |
| `result.reply.rtt`                                                                                      | `reply.rtt` (`None` em timeout; antes era `inf`) |
| `result.request.addr`                                                                                   | `reply.target`                                   |
| `result.reply.received_packet.ip_header.src_addr`                                                       | `reply.addr`                                     |
| `result.error`                                                                                          | `reply.error`                                    |
| `client.traceroute()` devolve `TracerouteResult`                                                        | devolve `list[Hop]`                              |
| `hop.probes`                                                                                            | `hop.replies`                                    |
| `Client(resolve_dns_default=True)`                                                                      | `client.traceroute(host, resolve_dns=True)`      |
| `AsyncClient`                                                                                           | removido; chame `Client` a partir de uma thread  |
| `Client.use_socket`                                                                                     | removido                                         |
| `EchoRequest`, `EchoReply`, `ICMPPacket`, `IPHeader`, `SentPacket`, `ReceivedPacket`, `TracerouteEntry` | removidos; veja `Reply` e `Hop`                  |
| `icmpx --bootstrap-cap`                                                                                 | removido; veja [Permissões](permissions.md)      |
| `examples/mtr.py`, `examples/multiping.py`                                                              | removidos; use `icmpx tui` ou `icmpx gui`        |
