# Desenvolvimento

[Arquitetura](architecture.md) explica como o código é dividido e como uma sonda funciona.
O [Design](https://github.com/fabiohcsouza/icmpx/blob/main/DESIGN.md), em inglês, tem as regras das duas interfaces.

```bash
uv sync                  # instala as dependências, inclusive o grupo dev
uv sync --extra desktop  # também instala a interface desktop (Python 3.14 ou mais novo)
uv run task check        # formatação, lint, markdown, tipos, segurança e testes
uv run task fmt          # aplica formatação e correções
uv run pytest            # só os testes
uv build                 # sdist e wheel em dist/
```
