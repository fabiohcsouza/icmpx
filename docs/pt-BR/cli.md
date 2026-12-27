# Linha de comando

Ping, traceroute e MTR direto do shell.

```bash
icmpx                          # interface de terminal (o padrão)
icmpx tui                      # interface de terminal
icmpx gui                      # interface desktop (precisa de icmpx[desktop])
icmpx ping HOST [-c 4] [-i 1.0] [-s 0] [-W 1.0]
icmpx trace HOST [-m 30] [-n] [-W 1.0]
icmpx mtr HOST [-c 10] [-i 1.0] [-m 30] [-n] [-s 0] [-W 1.0]
```

## Opções

| Opção              | Comandos               | Significado                         | Padrão    |
| ------------------ | ---------------------- | ----------------------------------- | --------- |
| `-c`, `--count`    | `ping`, `mtr`          | pings, ou rodadas do MTR            | 4 e 10    |
| `-i`, `--interval` | `ping`, `mtr`          | segundos entre eles                 | 1.0       |
| `-s`, `--size`     | `ping`, `mtr`          | bytes de dados                      | 0         |
| `-W`, `--timeout`  | `ping`, `trace`, `mtr` | segundos de espera por uma resposta | 1.0       |
| `-m`, `--max-hops` | `trace`, `mtr`         | maior TTL                           | 30        |
| `-n`, `--no-dns`   | `trace`, `mtr`         | não resolver os nomes dos saltos    | desligado |

`Ctrl+C` para antes e mantém o que foi medido.

No terminal, `trace` e `mtr` seguem o tema, o spinner e as linhas de tabela salvos na interface de terminal
([`f3`](terminal-ui.md)), e o `ping` desenha a tendência na cor do tema. Uma grade que não cabe no terminal fica
de fora. Com pipe, a saída é sempre texto puro.

## ping

Uma linha por resposta. No terminal, a tendência das últimas respostas fica logo abaixo.

=== "Comando"

    ```bash
    icmpx ping 127.0.0.1 -c 3
    ```

=== "Saída"

    ```text
    127.0.0.1 seq=1 ttl=64 rtt=0.15 ms
    127.0.0.1 seq=2 ttl=64 rtt=0.10 ms
    127.0.0.1 seq=3 ttl=64 rtt=0.21 ms
    3 sent, 3 received, 0% loss, min/avg/max/stdev = 0.10/0.15/0.21/0.04 ms
    ```

![icmpx ping em um terminal, com a linha de tendência](assets/images/cli-ping.svg)

## trace

No terminal, uma tabela se preenche abaixo do prompt e fica lá. Com pipe, sai uma linha por salto.

=== "No terminal"

    ![A tabela do icmpx trace](assets/images/cli-trace.svg)

=== "Com pipe"

    ```bash
    icmpx trace 127.0.0.1 -n | cat
    ```

    ```text
     1  127.0.0.1  0.15 ms  0.04 ms  0.03 ms
    ```

## mtr

A rota repetidas vezes, com perda e latência por salto. Com pipe, sai a tabela final.

=== "No terminal"

    ![A tabela do icmpx mtr em execução](assets/images/cli-mtr.svg)

=== "Com pipe"

    ```bash
    icmpx mtr 127.0.0.1 -c 3 -i 0.2 -n | cat
    ```

    ```text
        Host        Loss  Sent   Last    Avg   Best  Worst  StDev
     1  127.0.0.1     0%     3    0.2    0.2    0.2    0.2    0.0
    ```

## Usos do dia a dia

O host está no ar? O status de saída responde, então a saída pode sumir.

```bash
icmpx ping 1.1.1.1 -c 1 > /dev/null && echo up || echo down
```

Um ping mais rápido, com payload maior:

=== "Comando"

    ```bash
    icmpx ping 127.0.0.1 -c 4 -i 0.2 -s 56
    ```

=== "Saída"

    ```text
    127.0.0.1 seq=1 ttl=64 rtt=0.11 ms
    127.0.0.1 seq=2 ttl=64 rtt=0.14 ms
    127.0.0.1 seq=3 ttl=64 rtt=0.15 ms
    127.0.0.1 seq=4 ttl=64 rtt=0.14 ms
    4 sent, 4 received, 0% loss, min/avg/max/stdev = 0.11/0.14/0.15/0.01 ms
    ```

Um host que não responde:

=== "Comando"

    ```bash
    icmpx ping 192.0.2.1 -c 2 -i 0.2 -W 0.5
    ```

=== "Saída"

    ```text
    192.0.2.1 seq=1 timeout
    192.0.2.1 seq=2 timeout
    2 sent, 0 received, 100% loss
    ```

Guardar o relatório de uma rota em arquivo, com 100 rodadas:

```bash
icmpx mtr 1.1.1.1 -c 100 > route.txt
```

## Status de saída

| Comando | 0 quando                       |
| ------- | ------------------------------ |
| `ping`  | chegou pelo menos uma resposta |
| `trace` | o destino respondeu            |
| `mtr`   | o destino respondeu            |

Nos outros casos, e em qualquer erro, o status é 1.
