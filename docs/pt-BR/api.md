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

## Client

```py
Client(timeout: float = 1.0, ttl: int = 64, source: str | None = None, privileged: bool = False)
```

Um socket IPv4, aberto no primeiro uso e fechado por `close()` ou no fim do bloco `with`.
Um client não é seguro entre threads: use um por thread.

- `timeout`: segundos de espera por cada resposta.
- `ttl`: TTL de `probe` e `ping`.
- `source`: endereço local de origem. O Windows ignora.
- `privileged`: usar um socket raw, nunca um socket de ping.

```py
client.probe(target, *, ttl=None, timeout=None, size=0) -> Reply
client.ping(target, count=4, *, interval=1.0, timeout=None, size=0) -> list[Reply]
client.traceroute(target, *, max_hops=30, probes=3, timeout=None, size=0, resolve_dns=False) -> list[Hop]
client.hops(target, *, max_hops=30, probes=3, timeout=None, size=0, resolve_dns=False) -> Iterator[Hop]
client.close() -> None
```

`ttl` e `timeout` em `None` usam os valores do client. `hops` é o `traceroute` entregando cada salto assim que
é medido.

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

Envia `count` echo requests, um a cada `interval` segundos, em um socket aberto para essa chamada.

```python
from icmpx import ping

for reply in ping("127.0.0.1", count=2, interval=0.2):
    print(reply)
```

## traceroute

```py
traceroute(target, *, max_hops=30, probes=3, timeout=1.0, size=0, resolve_dns=False) -> list[Hop]
```

Sonda cada TTL a partir de 1, `probes` vezes. Para quando o destino responde, quando uma resposta diz que o
destino é inalcançável, ou em `max_hops`. `resolve_dns` preenche `Hop.hostname`.

```python
from icmpx import traceroute

for hop in traceroute("127.0.0.1", probes=1, resolve_dns=True):
    print(hop)
```

## probe

```py
probe(target, *, ttl=64, timeout=1.0, size=0) -> Reply
```

Envia um echo request em um socket aberto para essa chamada.

```python
from icmpx import probe

reply = probe("127.0.0.1")
print(reply.ok, reply.addr, reply.rtt)
```

## Reply

Uma dataclass imutável. Um timeout ou um erro ICMP também é um `Reply`, não uma exceção.

| Atributo  | Tipo              | Significado                                                     |
| --------- | ----------------- | --------------------------------------------------------------- |
| `target`  | `str`             | endereço para onde o pedido foi enviado                         |
| `seq`     | `int`             | número de sequência                                             |
| `addr`    | `str` ou `None`   | quem respondeu: o destino, ou um roteador no caminho            |
| `rtt`     | `float` ou `None` | ida e volta em ms; `None` em um timeout                         |
| `ttl`     | `int` ou `None`   | TTL do pacote de resposta                                       |
| `type`    | `int` ou `None`   | tipo ICMP da resposta                                           |
| `code`    | `int` ou `None`   | código ICMP da resposta                                         |
| `ok`      | `bool`            | o próprio destino respondeu ao echo                             |
| `timeout` | `bool`            | nada respondeu                                                  |
| `error`   | `str` ou `None`   | `None` em um echo reply; senão `timeout` ou o nome do erro ICMP |

`print(reply)` mostra uma linha como `127.0.0.1 seq=1 ttl=64 rtt=0.15 ms`.

## Hop

Uma dataclass imutável para um TTL de uma rota.

| Atributo   | Tipo                | Significado                            |
| ---------- | ------------------- | -------------------------------------- |
| `ttl`      | `int`               | o TTL sondado                          |
| `replies`  | `tuple[Reply, ...]` | uma por pedido                         |
| `addr`     | `str` ou `None`     | primeiro endereço que respondeu        |
| `hostname` | `str` ou `None`     | o nome dele, com `resolve_dns=True`    |

## Stats

Estatísticas sobre as respostas, em memória constante. Toda resposta com `rtt` conta como recebida.
É imutável: `add` retorna o próximo valor.

| Membro                      | Significado                        |
| --------------------------- | ---------------------------------- |
| `add(reply)`                | o `Stats` com essa resposta somada |
| `sent`, `received`          | contagens                          |
| `loss`                      | pedidos perdidos, em porcentagem   |
| `last`, `min`, `max`, `avg` | ms, `None` sem resposta            |
| `stdev`                     | desvio padrão populacional, ms     |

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

O endereço IPv4 de `host`. Levanta `socket.gaierror` quando não há nenhum.

```python
from icmpx import resolve

print(resolve("localhost"))
```

## reverse_dns

```py
reverse_dns(addr: str) -> str | None
```

O nome de um endereço, ou `None` quando não há.

```python
from icmpx import reverse_dns

print(reverse_dns("127.0.0.1"))
```

## SocketPermissionError

Um `PermissionError` levantado quando não dá para abrir um socket ICMP: não há socket de ping e o processo não é
root nem tem `CAP_NET_RAW`. Veja [Permissões](permissions.md).

```python
from icmpx import SocketPermissionError, probe

try:
    print(probe("127.0.0.1"))
except SocketPermissionError as error:
    print(error)
```

## Vindo da 0.1

A 0.2 substituiu os objetos da 0.1. A tabela com os nomes antigos e novos está no
[README](https://github.com/fabiohcsouza/icmpx#migrating-from-01).
