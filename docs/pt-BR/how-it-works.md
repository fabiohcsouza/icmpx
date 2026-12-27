# Arquitetura

Como o icmpx é feito, do socket à tela.

Uma classe, `Client`, envia os echo requests ICMP e espera as respostas. As funções `ping`, `traceroute` e
`probe`, a linha de comando, a interface de terminal e a interface desktop usam essa classe.

| Caminho              | O que faz                                                                 |
| -------------------- | ------------------------------------------------------------------------- |
| `icmpx/_client.py`   | `Client`, as três funções, resolução de nomes, pedidos e respostas        |
| `icmpx/_windows.py`  | o mesmo echo pela API ICMP do Windows                                     |
| `icmpx/_models.py`   | `Reply`, `Hop` e `Stats`: resultados imutáveis, sem código de rede        |
| `icmpx/__main__.py`  | o comando `icmpx` e suas opções                                           |
| `icmpx/_mtr.py`      | as rodadas do MTR na linha de comando e a tabela em texto                 |
| `icmpx/_live.py`     | as tabelas que `trace` e `mtr` desenham no terminal                       |
| `icmpx/tui/`         | a interface de terminal                                                   |
| `icmpx/gui/`         | a interface desktop, com o extra `desktop`                                |
| `packaging/`         | o instalador do Windows, o AppImage e as pastas portáteis                 |

`import icmpx` carrega só a biblioteca.

```text
seu script            --+
linha de comando      --+
interface de terminal --+--> Client --+--> socket ICMP (Linux, macOS)
interface desktop     --+             +--> API ICMP do Windows
```

## Um pedido

Um pedido (probe) é um echo request e a resposta dele. Ping, traceroute e MTR são feitos deles.

1. O `Client` define o TTL e envia um echo request com um número de sequência.
2. O destino responde com um echo reply, ou um roteador responde com um erro ICMP, ou nada chega a tempo.
3. O resultado é um `Reply`: com `ok` verdadeiro, com um `error`, ou com `rtt` igual a `None`.

O `rtt` é medido com um relógio monotônico, de logo antes do envio até logo depois da leitura da resposta.
Uma resposta a outro pedido é ignorada, e a espera continua pelo tempo que resta.

## Qual socket

| Sistema      | Caminho             | Precisa de            | Como a resposta é identificada                          |
| ------------ | ------------------- | --------------------- | ------------------------------------------------------- |
| Linux        | socket de ping      | um grupo permitido    | o kernel entrega só as respostas deste socket           |
| macOS        | socket de ping      | nada                  | checksum, endereço, identificador e número de sequência |
| Linux, macOS | socket raw          | root ou `CAP_NET_RAW` | checksum, endereço, identificador e número de sequência |
| Windows      | API ICMP do sistema | nada                  | o sistema identifica e retorna um status                |

O socket raw é usado quando o socket de ping está fechado, ou com `privileged=True`.
Veja [Permissões](permissions.md).

## Traceroute e MTR

Cada roteador diminui o TTL em um. O que chega a zero descarta o pacote e responde "time exceeded", o que
revela o endereço dele. O traceroute envia pedidos com TTL 1, 2, 3 e assim por diante.

Ele termina quando o destino responde, quando uma resposta diz que o destino é inalcançável, ou em
`max_hops`. O MTR repete esse caminho, um pedido por salto em cada rodada, e mantém um `Stats` por salto.
`Stats` guarda só contadores e somas, então uma execução longa usa a mesma memória.

```text
Client -- TTL 1 --> router 1     time exceeded
Client -- TTL 2 --> router 2     time exceeded
Client -- TTL 3 --> destino      echo reply
```

## As duas interfaces

Cada aba roda a ferramenta em uma thread separada, então a tela nunca espera a rede.

- Os jobs (`jobs.py`) sondam, entregam um resultado e esperam a próxima rodada. Parar encerra a espera na hora.
- O estado (`state.py`) guarda as abas, as configurações e o histórico. Resultados de um início anterior são
  descartados.
- As views (`tui/view.py`, `gui/tab.py`) desenham o estado.
- Um ping em vários hosts envia a todos ao mesmo tempo, então um host calado não atrasa os outros.

O repositório tem a mesma página [com diagramas](https://github.com/fabiohcsouza/icmpx/blob/dev/docs/architecture-PT-BR.md).
