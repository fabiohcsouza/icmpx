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

## Teclas

| Tecla         | Ação                                  |
| ------------- | ------------------------------------- |
| `Enter`       | iniciar, a partir do campo de destino |
| `Ctrl+K`      | paleta de comandos                    |
| `n`           | nova aba                              |
| `s`           | iniciar ou parar a aba atual          |
| `1`..`9`      | ir para uma aba                       |
| `w`, `Ctrl+W` | fechar a aba atual                    |
| `Ctrl+B`      | recolher a barra lateral em ícones    |
| `,`           | configurações                         |
| `Ctrl+Q`      | sair                                  |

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
