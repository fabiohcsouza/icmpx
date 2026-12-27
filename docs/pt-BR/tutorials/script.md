# Usar os resultados em um script

Transforme as respostas em um status de saída e um arquivo CSV.

## As respostas

Cada `Reply` tem `addr`, `rtt` em milissegundos (`None` em um timeout), `ttl`, `ok` e `error`.
Um timeout é uma resposta normal, então não precisa de `try`.

## O script

```python
import csv
import sys

from icmpx import ping

host = sys.argv[1] if len(sys.argv) > 1 else "1.1.1.1"
replies = ping(host, count=3, interval=0.5)

with open("ping.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["seq", "addr", "rtt_ms", "error"])
    for reply in replies:
        writer.writerow([reply.seq, reply.addr, reply.rtt, reply.error])

sys.exit(0 if any(reply.ok for reply in replies) else 1)
```

Salve como `check.py`. Ele sai com status 1 quando o host não responde.

## Usar

=== "Comando"

    ```bash
    python check.py 127.0.0.1 && echo no ar
    ```

=== "Saída"

    ```text
    no ar
    ```

## Quando não dá para enviar

Falta de permissão, um nome que não resolve ou falta de rota levantam uma exceção. `SocketPermissionError` e
`socket.gaierror` são tipos de `OSError`, então um `except OSError` cobre os três.

## Sem código

A linha de comando também define o status de saída: `icmpx ping HOST -c 3` retorna 0 quando chega pelo menos
uma resposta.
