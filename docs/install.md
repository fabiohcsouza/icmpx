# Install

The library needs Python 3.11 or newer. The desktop UI needs Python 3.14 or newer and the `desktop` extra.

=== "Linux"

    === "uv"

        ```bash
        uv add icmpx                  # library, command line and terminal UI
        uv add 'icmpx[desktop]'       # also the desktop UI
        ```

    === "pip"

        ```bash
        pip install icmpx
        pip install 'icmpx[desktop]'
        ```

    === "AppImage"

        Download the `.AppImage` from the [latest release](https://github.com/fabiohcsouza/icmpx/releases/latest).
        It opens the desktop UI. With arguments, it is the command line.

        ```bash
        chmod +x icmpx-*.AppImage
        ./icmpx-*.AppImage
        ./icmpx-*.AppImage ping 1.1.1.1
        ```

    === "Portable"

        Download the `.tar.gz` from the [latest release](https://github.com/fabiohcsouza/icmpx/releases/latest).
        `icmpx-gui` is the desktop UI and `icmpx` the command line.

        ```bash
        tar -xzf icmpx-*-linux-x86_64.tar.gz
        ./icmpx/icmpx ping 1.1.1.1
        ```

    === "Arch Linux"

        `icmpx` is the terminal UI and the command line, `icmpx-gui` the desktop UI.

        ```bash
        curl -fsSL --create-dirs -o ~/icmpx-bin/PKGBUILD https://raw.githubusercontent.com/fabiohcsouza/icmpx/dev/packaging/aur/PKGBUILD
        ```

        ```bash
        makepkg -si -D ~/icmpx-bin
        ```

=== "Windows"

    === "uv"

        ```powershell
        uv add icmpx                  # library, command line and terminal UI
        uv add 'icmpx[desktop]'       # also the desktop UI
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

    === "Installer"

        Download the `.msi` from the [latest release](https://github.com/fabiohcsouza/icmpx/releases/latest).
        It installs the desktop UI with a Start menu shortcut.

    === "Portable"

        Download the `.zip` from the [latest release](https://github.com/fabiohcsouza/icmpx/releases/latest).
        `icmpx-gui.exe` is the desktop UI and `icmpx.exe` the command line.

=== "macOS"

    === "uv"

        ```bash
        uv add icmpx                  # library, command line and terminal UI
        uv add 'icmpx[desktop]'       # also the desktop UI
        ```

    === "pip"

        ```bash
        pip install icmpx
        pip install 'icmpx[desktop]'
        ```

The release files are 64-bit and carry everything inside, so they need no Python.

## Run without installing

With [uv](https://docs.astral.sh/uv/), every command runs from PyPI.

```bash
uvx icmpx@latest                                            # terminal UI
uvx icmpx@latest ping 1.1.1.1 -c 4
uvx icmpx@latest trace 1.1.1.1
uvx icmpx@latest mtr 1.1.1.1
uvx --python 3.14 --from 'icmpx[desktop]@latest' icmpx gui  # desktop UI
```

On Linux, see [Permissions](permissions.md) if a command says it cannot open a socket.
