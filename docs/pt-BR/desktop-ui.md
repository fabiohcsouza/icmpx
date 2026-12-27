# Interface desktop

Uma janela com abas para as três ferramentas.

!!! info "Requisitos"

    A interface desktop precisa de Python 3.14 ou mais novo e do extra `desktop`, ou de um
    [arquivo do release](install.md).

```bash
icmpx gui
```

=== "Claro"

    ![Interface desktop, tema claro: ping em três hosts](assets/images/desktop-ping-light.png)

=== "Escuro"

    ![Interface desktop, tema escuro: ping em três hosts](assets/images/desktop-ping-dark.png)

## A janela

As abas podem ser arrastadas para dividir a tela em painéis. Cada aba tem uma barra de pedido (ferramenta,
destino, opções, Start), uma linha de status, um gráfico e uma tabela. Uma aba de Ping aceita até 10 hosts,
separados por espaços. Dá para ter até 9 abas abertas.

A barra lateral lista os destinos salvos e as execuções recentes. Um clique em uma execução mostra os
resultados de novo.

=== "Claro"

    ![Interface desktop, tema claro: MTR até www.example.com](assets/images/desktop-mtr-light.png)

=== "Escuro"

    ![Interface desktop, tema escuro: MTR até www.example.com](assets/images/desktop-mtr-dark.png)

## O que dá para fazer

| Para                                   | Use                                                   |
| -------------------------------------- | ----------------------------------------------------- |
| fazer ping em até 10 hosts lado a lado | uma aba Ping, hosts separados por espaço              |
| ver a rota até um host                 | uma aba Traceroute                                    |
| acompanhar perda e latência por salto  | uma aba MTR                                           |
| mudar uma execução                     | o botão de opções ao lado do alvo                     |
| comparar duas execuções                | arraste uma aba para o lado e divida a janela         |
| deixar um alvo à mão                   | File, Save target                                     |
| ver uma execução antiga                | clique nela em Recent                                 |
| levar os resultados                    | File: Export results as CSV, gráfico ou janela em PNG |
| achar qualquer ação                    | `Ctrl+K`                                              |
| mudar a aparência                      | o botão de tema e o de paleta no topo                 |
| ver a rota como um desenho             | Map, numa aba Traceroute ou MTR                       |
| saber quando um host se cala           | uma notificação do sistema durante o ping             |

## Traceroute

Uma linha por salto, com o nome e as três sondas. `*` é uma sonda sem resposta.

=== "Claro"

    ![Interface desktop: traceroute até www.example.com, cinco saltos](assets/images/desktop-trace-light.png)

=== "Escuro"

    ![Interface desktop: traceroute até www.example.com, cinco saltos](assets/images/desktop-trace-dark.png)

## Mapa da rota

=== "Claro"

    ![Interface desktop: o mapa da rota de um MTR](assets/images/desktop-map-light.png)

=== "Escuro"

    ![Interface desktop: o mapa da rota de um MTR](assets/images/desktop-map-dark.png)

Map desenha cada salto como um cartão: verde sem perda, vermelho com perda, sem cor quando o salto não responde. Arraste para mover, `Ctrl` e a roda para o zoom.

## Notificações

Quando um host do ping fica três vezes seguidas sem responder, o sistema mostra uma notificação, com o botão Stop ping no Windows e no Linux, e outra quando o host volta. Dá para desligar em Settings.

Numa janela estreita a barra lateral aberta some; o botão da barra traz os ícones de volta.

## Paleta de comandos

`Ctrl+K` acha abas abertas, execuções recentes e todos os comandos dos menus.

=== "Claro"

    ![Interface desktop: a paleta de comandos](assets/images/desktop-palette-light.png)

=== "Escuro"

    ![Interface desktop: a paleta de comandos](assets/images/desktop-palette-dark.png)

## Ajustes

Com o que uma aba nova começa: timeout, payload, intervalo, saltos, sondas por salto, nomes dos hosts e tema.

=== "Claro"

    ![Interface desktop: os ajustes](assets/images/desktop-settings-light.png)

=== "Escuro"

    ![Interface desktop: os ajustes](assets/images/desktop-settings-dark.png)

## Teclas

| Tecla                        | Ação                                      |
| ---------------------------- | ----------------------------------------- |
| `Enter`                      | iniciar, a partir do campo de destino     |
| `Ctrl+K`                     | paleta de comandos                        |
| `n`                          | nova aba                                  |
| `s`                          | iniciar ou parar a aba atual              |
| `1`..`9`                     | ir para uma aba                           |
| `w`, `Ctrl+W`                | fechar a aba atual                        |
| `Ctrl+B`                     | recolher a barra lateral em ícones        |
| `,`                          | configurações                             |
| `Ctrl+Q`                     | sair                                      |

Teclas sem `Ctrl` não fazem nada enquanto você digita em um campo.

## Exportação e dados

Exporte os resultados em CSV, ou o gráfico ou a janela inteira em PNG.
Configurações, tema, cores e histórico ficam salvos entre execuções, em `prefs.json` e `data.json`:

| Sistema | Pasta                                 |
| ------- | ------------------------------------- |
| Linux   | `~/.config/icmpx`                     |
| macOS   | `~/Library/Application Support/icmpx` |
| Windows | `%APPDATA%\icmpx`                     |

Feita com [ardor](https://pypi.org/project/pyardor/).
