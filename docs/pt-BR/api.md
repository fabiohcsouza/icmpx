# API Python

Todos os nomes que `import icmpx` oferece.

| Nome                                              | O que é                        |
| ------------------------------------------------- | ------------------------------ |
| [`Client`](#client)                               | echo ICMP em um socket         |
| [`ping`](#ping)                                   | vários pedidos a um host       |
| [`traceroute`](#traceroute)                       | a rota até um host             |
| [`probe`](#probe)                                 | um pedido                      |
| [`Reply`](#reply)                                 | a resposta a um pedido         |
| [`Hop`](#hop)                                     | um TTL de uma rota             |
| [`Stats`](#stats)                                 | estatísticas acumuladas        |
| [`resolve`](#resolve)                             | nome de host para IPv4         |
| [`reverse_dns`](#reverse_dns)                     | endereço para nome             |
| [`SocketPermissionError`](#socketpermissionerror) | não dá para abrir um socket    |

Os tempos `timeout` e `interval` são em segundos e `rtt` em milissegundos. `size` é o tamanho dos dados em bytes,
de 0 a 65499. `ttl` vai de 1 a 255. Um valor fora do intervalo levanta `ValueError`.

## Como usar

Comece pelas funções: `ping`, `traceroute` e `probe` abrem um socket, fazem o trabalho e fecham. Use o
[`Client`](#client) quando for mandar muitos pedidos. Toda resposta é um valor: um timeout é um `Reply` com
`ok` falso, não uma exceção.

### O host está no ar?

```python
from icmpx import probe

reply = probe("1.1.1.1", timeout=2.0)
print("up" if reply.ok else f"down: {reply.error}")
```

### Perda e latência

```python
from icmpx import Stats, ping

stats = Stats()
for reply in ping("1.1.1.1", count=5, interval=0.2):
    stats = stats.add(reply)
print(f"{stats.loss:.0f}% loss, {stats.avg:.1f} ms average")
```

### Quem está no caminho

`hops` entrega cada salto assim que ele é medido.

```python
from icmpx import Client

with Client() as client:
    for hop in client.hops("1.1.1.1", resolve_dns=True):
        times = [f"{r.rtt:.1f}" if r.rtt is not None else "*" for r in hop.replies]
        print(hop.ttl, hop.addr or "*", hop.hostname or "", *times)
```

### Vários hosts ao mesmo tempo

Uma thread por host. Cada chamada abre o próprio socket.

```python
from concurrent.futures import ThreadPoolExecutor

from icmpx import probe

hosts = ["1.1.1.1", "8.8.8.8"]
with ThreadPoolExecutor() as pool:
    for host, reply in zip(hosts, pool.map(probe, hosts)):
        print(host, reply.rtt, reply.error)
```

### Em código async

Rode a chamada em uma thread, para o event loop continuar livre.

```python
import asyncio

from icmpx import ping


async def main() -> None:
    replies = await asyncio.to_thread(ping, "1.1.1.1", 3, interval=0.2)
    print(sum(r.ok for r in replies), "answers")


asyncio.run(main())
```

A referência abaixo sai das docstrings do código, que são em inglês.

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

## Vindo da 0.1

A 0.2 substituiu os objetos da 0.1. A tabela com os nomes antigos e novos está no
[página de migração](migration.md).
