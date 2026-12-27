# Instalação

A biblioteca precisa de Python 3.11 ou mais novo. A interface desktop precisa de Python 3.14 ou mais novo e do
extra `desktop`.

=== "Linux"

    === "uv"

        ```bash
        uv add icmpx                  # biblioteca, linha de comando e interface de terminal
        uv add 'icmpx[desktop]'       # também a interface desktop
        ```

    === "pip"

        ```bash
        pip install icmpx
        pip install 'icmpx[desktop]'
        ```

    === "AppImage"

        Baixe o `.AppImage` do [último release](https://github.com/fabiohcsouza/icmpx/releases/latest).
        Ele abre a interface desktop. Com argumentos, é a linha de comando.

        ```bash
        chmod +x icmpx-*.AppImage
        ./icmpx-*.AppImage
        ./icmpx-*.AppImage ping 1.1.1.1
        ```

    === "Portátil"

        Baixe o `.tar.gz` do [último release](https://github.com/fabiohcsouza/icmpx/releases/latest).
        `icmpx-gui` é a interface desktop e `icmpx` é a linha de comando.

        ```bash
        tar -xzf icmpx-*-linux-x86_64.tar.gz
        ./icmpx/icmpx ping 1.1.1.1
        ```

    === "Arch Linux"

        `icmpx` é a interface de terminal e a linha de comando; `icmpx-gui`, a interface desktop.

        ```bash
        curl -fsSL --create-dirs -o ~/icmpx-bin/PKGBUILD https://raw.githubusercontent.com/fabiohcsouza/icmpx/dev/packaging/aur/PKGBUILD
        ```

        ```bash
        makepkg -si -D ~/icmpx-bin
        ```

=== "Windows"

    === "uv"

        ```powershell
        uv add icmpx                  # biblioteca, linha de comando e interface de terminal
        uv add 'icmpx[desktop]'       # também a interface desktop
        ```

    === "pip"

        ```powershell
        pip install icmpx
        pip install 'icmpx[desktop]'
        ```

    === "winget"

        ```powershell
        winget install oornnery.icmpx
        ```

    === "Instalador"

        Baixe o `.msi` do [último release](https://github.com/fabiohcsouza/icmpx/releases/latest).
        Ele instala a interface desktop com um atalho no menu Iniciar.

    === "Portátil"

        Baixe o `.zip` do [último release](https://github.com/fabiohcsouza/icmpx/releases/latest).
        `icmpx-gui.exe` é a interface desktop e `icmpx.exe` é a linha de comando.

=== "macOS"

    === "uv"

        ```bash
        uv add icmpx                  # biblioteca, linha de comando e interface de terminal
        uv add 'icmpx[desktop]'       # também a interface desktop
        ```

    === "pip"

        ```bash
        pip install icmpx
        pip install 'icmpx[desktop]'
        ```

Os arquivos do release são de 64 bits e trazem tudo dentro, então não precisam de Python.

## Rodar sem instalar

Com o [uv](https://docs.astral.sh/uv/), todos os comandos rodam direto do PyPI.

```bash
uvx icmpx@latest                                            # interface de terminal
uvx icmpx@latest ping 1.1.1.1 -c 4
uvx icmpx@latest trace 1.1.1.1
uvx icmpx@latest mtr 1.1.1.1
uvx --python 3.14 --from 'icmpx[desktop]@latest' icmpx gui  # interface desktop
```

No Linux, veja [Permissões](permissions.md) se um comando disser que não consegue abrir um socket.
