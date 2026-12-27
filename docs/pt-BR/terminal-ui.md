# Interface de terminal

Ping, Traceroute e MTR em abas que rodam lado a lado.

```bash
icmpx
```

=== "Escuro"

    ![Interface de terminal, tema tokyo-night: ping em três hosts](assets/images/tui-ping-dark.svg)

=== "Claro"

    ![Interface de terminal, tema catppuccin-latte: ping em três hosts](assets/images/tui-ping-light.svg)

## A tela

Cada aba tem uma barra de pedido (ferramenta, destino, opções, Start), uma linha de status, um gráfico e uma
tabela. O cabeçalho tem o botão da barra lateral, a paleta de comandos, quantas abas estão rodando e o seletor
de tema. A barra lateral tem New tab, destinos fixados, execuções recentes, Theme, Look, Settings e Keys.
`ctrl+b` a recolhe em ícones em um terminal de 120 colunas por 30 linhas ou mais, e a esconde em um menor.

Uma aba de Ping aceita até 10 hosts, separados por espaços. Dá para ter até 9 abas abertas.

=== "Escuro"

    ![Interface de terminal: MTR com perda e latência por salto](assets/images/tui-mtr-dark.svg)

=== "Claro"

    ![Interface de terminal, tema claro: MTR com perda e latência por salto](assets/images/tui-mtr-light.svg)

## Teclas

| Tecla                   | Ação                                                             |
| ----------------------- | ---------------------------------------------------------------- |
| `enter`                 | iniciar, a partir do campo de destino                            |
| `ctrl+r`                | iniciar ou parar a aba aberta                                    |
| `esc`                   | parar uma ferramenta em execução; fechar um diálogo              |
| `alt+p` `alt+t` `alt+m` | nova aba de Ping, Traceroute ou MTR                              |
| `ctrl+o`                | trocar a ferramenta de uma aba que ainda não rodou               |
| `alt+w`                 | fechar a aba                                                     |
| `alt+1`..`9`            | ir para uma aba                                                  |
| `ctrl+pgdn` `ctrl+pgup` | próxima aba ou anterior                                          |
| `ctrl+b`                | abrir ou recolher a barra lateral; `enter` abre um recente       |
| `alt+s`                 | fixar ou soltar o destino                                        |
| `alt+h`                 | limpar o histórico                                               |
| `ctrl+s`                | salvar um relatório da última execução (`.txt`, `.csv` e `.svg`) |
| `ctrl+l`                | limpar os resultados                                             |
| `f10`                   | barra de menus                                                   |
| `ctrl+p`                | paleta de comandos                                               |
| `ctrl+t`                | seletor de tema                                                  |
| `f1`                    | teclas                                                           |
| `f2`                    | configurações: os padrões de uma aba nova                        |
| `f3`                    | aparência: tema, bordas, abas, campos, ícones, espaçamento       |
| `ctrl+q`, `ctrl+c`      | sair                                                             |

## Temas e histórico

São 13 temas (`ctrl+t`): tokyo-night, catppuccin-mocha, gruvbox, nord, light, rose-pine, dracula, kanagawa,
everforest, solarized-dark, solarized-light, catppuccin-latte e one-dark.

Os ícones (`f3`) são grandes (large), pequenos (small) ou ascii, que desenha a barra lateral, o cabeçalho e os
sinais do app em ASCII puro. `icmpx trace` e `icmpx mtr` seguem o tema, o spinner e as linhas de tabela salvos.

Configurações, tema, aparência e histórico ficam salvos entre execuções, em `tui.json`:

| Sistema | Pasta                                 |
| ------- | ------------------------------------- |
| Linux   | `~/.config/icmpx`                     |
| macOS   | `~/Library/Application Support/icmpx` |
| Windows | `%APPDATA%\icmpx`                     |

`ctrl+s` grava o relatório na pasta em que o icmpx está rodando.
Feita com [tuitela](https://pypi.org/project/tuitela/).
