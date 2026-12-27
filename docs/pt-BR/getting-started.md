# Começando

Envie echo requests pelo Python e leia as respostas.

## Três funções

Cada uma abre o próprio socket e o fecha ao retornar.

```python
import icmpx

for reply in icmpx.ping("1.1.1.1", count=3):
    print(reply)

for hop in icmpx.traceroute("1.1.1.1"):
    print(hop)

reply = icmpx.probe("1.1.1.1")
print(reply.rtt, reply.error)
```

- `ping` envia `count` pedidos, um a cada `interval` segundos, e retorna uma lista de `Reply`.
- `traceroute` retorna uma lista de `Hop`, um por TTL, até o destino.
- `probe` envia um pedido e retorna um `Reply`.

## Manter o socket aberto

Para várias chamadas, use `Client`. Ele mantém um socket aberto até o fim do bloco `with`.

```python
from icmpx import Client, Stats

with Client(timeout=2.0) as client:
    stats = Stats()
    for reply in client.ping("8.8.8.8", count=5, interval=0.5):
        stats = stats.add(reply)
    print(stats)
```

`Stats` é imutável: `add` retorna o próximo valor. Um `Client` não é seguro entre threads; use um por thread.

## Timeouts e erros

Um timeout ou um erro ICMP é um `Reply` normal. Confira `ok` e `error`.

```python
from icmpx import probe

reply = probe("127.0.0.1", timeout=0.5)
if reply.ok:
    print(f"{reply.addr} respondeu em {reply.rtt:.2f} ms")
else:
    print(f"sem echo: {reply.error}")
```

Exceções ficam para o que impede o envio:

| Exceção                 | Quando                                                              |
| ----------------------- | ------------------------------------------------------------------- |
| `SocketPermissionError` | não dá para abrir um socket ICMP: veja [Permissões](permissions.md) |
| `socket.gaierror`       | o nome não resolve para um endereço IPv4                            |
| `OSError`               | o sistema não consegue enviar, por exemplo sem rota                 |
| `ValueError`            | `ttl` ou `size` fora do intervalo                                   |

## Mais

A pasta [`examples/`](https://github.com/fabiohcsouza/icmpx/tree/main/examples) tem scripts prontos para rodar.

```bash
uv run python examples/monitor.py 1.1.1.1 8.8.8.8
```
