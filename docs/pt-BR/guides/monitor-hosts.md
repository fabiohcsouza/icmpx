# Monitorar vários hosts

Faça ping em uma lista de hosts, um de cada vez, e guarde as estatísticas de cada um.

## O script

Um `Client` sonda cada host e espera antes da próxima rodada. `Stats` soma as respostas de um host.
Um host que não responde conta como perda.

```python
import time

from icmpx import Client, Stats

HOSTS = ["1.1.1.1", "8.8.8.8"]
ROUNDS = 5
INTERVAL = 1.0  # segundos entre as rodadas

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

## Rodar

Salve o código como `monitor.py`.

=== "uv"

    ```bash
    uv run --with icmpx python monitor.py
    ```

=== "pip"

    ```bash
    pip install icmpx
    python monitor.py
    ```

## Rodar até o Ctrl+C

[`examples/monitor.py`](https://github.com/fabiohcsouza/icmpx/blob/main/examples/monitor.py) recebe os hosts
como argumentos e imprime as estatísticas quando você aperta Ctrl+C.

```bash
uv run python examples/monitor.py 1.1.1.1 8.8.8.8
```

## Sem código

A [interface de terminal](../terminal-ui.md) e a [interface desktop](../desktop-ui.md) fazem ping em vários
hosts ao mesmo tempo. Digite os hosts no campo de destino, separados por espaços.
