# Achar onde a rota fica lenta

Use o `mtr` para ver a perda e a latência em cada salto.

## Rodar o mtr

O `mtr` envia um pedido a cada salto em cada rodada. `-c` define as rodadas e `-n` pula o DNS reverso.

```bash
icmpx mtr 1.1.1.1 -c 20 -n
```

Uma rota com problema, com endereços de documentação:

```text
    Host            Loss  Sent   Last    Avg   Best  Worst  StDev
 1  192.0.2.1         0%    20    1.4    1.4    1.3    1.5    0.0
 2  192.0.2.254       0%    20    3.6   19.7    3.6   32.3    9.3
 3  198.51.100.5      0%    20    4.4    4.3    4.0    4.6    0.2
 4  198.51.100.17     0%    20   41.6   41.4   39.1   43.7    1.3
 5  203.0.113.10      0%    20   39.4   42.0   39.1   44.8    2.0
```

## Ler a tabela

Procure um aumento que se mantém. O salto 4 soma cerca de 37 ms e o destino continua com esse valor: o atraso
começa entre os saltos 3 e 4.

Um aumento que aparece em um salto só é outra coisa. O salto 2 é lento na média, mas o 3 volta a ser rápido:
esse roteador demora para responder ao pedido, não para encaminhar os seus pacotes. Com a perda vale o mesmo.

## O mesmo em Python

`traceroute` com mais pedidos por salto dá as respostas para montar a mesma visão.

```python
from icmpx import Client, Stats

with Client() as client:
    hops = client.traceroute("1.1.1.1", probes=5)

previous = 0.0
for hop in hops:
    stats = Stats()
    for reply in hop.replies:
        stats = stats.add(reply)
    if stats.avg is None:
        print(f"{hop.ttl:>2}  *")
        continue
    step = stats.avg - previous
    previous = stats.avg
    print(f"{hop.ttl:>2}  {hop.addr:<15}  {stats.avg:7.2f} ms  {step:+7.2f} ms  {stats.loss:.0f}% de perda")
```
