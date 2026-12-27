# Desktop UI

One window of tabs for the three tools.

!!! info

    The desktop UI needs Python 3.14 or newer and the `desktop` extra, or a [release file](install.md).

```bash
icmpx gui
```

=== "Light"

    ![Desktop UI, light theme: ping to three hosts](assets/images/desktop-ping-light.png)

=== "Dark"

    ![Desktop UI, dark theme: ping to three hosts](assets/images/desktop-ping-dark.png)

## The window

Tabs can be dragged into split panes. Each tab has a request bar (tool, target, options, Start),
a status line, a chart and a table. A Ping tab takes up to 10 hosts, separated by spaces. Up to 9 tabs
can be open.

The sidebar lists saved targets and recent runs. A click on a run shows its results again.

=== "Light"

    ![Desktop UI, light theme: MTR to www.example.com](assets/images/desktop-mtr-light.png)

=== "Dark"

    ![Desktop UI, dark theme: MTR to www.example.com](assets/images/desktop-mtr-dark.png)

## Keys

| Key           | Action                        |
| ------------- | ----------------------------- |
| `Enter`       | start, from the target field  |
| `Ctrl+K`      | command palette               |
| `n`           | new tab                       |
| `s`           | start or stop the current tab |
| `1`..`9`      | go to a tab                   |
| `w`, `Ctrl+W` | close the current tab         |
| `Ctrl+B`      | collapse the sidebar to icons |
| `,`           | settings                      |
| `Ctrl+Q`      | quit                          |

Keys without `Ctrl` do nothing while you type in a field.

## Export and data

Export the results as CSV, or the chart or the whole window as PNG.
Settings, theme, colors and history are kept between runs, in `prefs.json` and `data.json`:

| System  | Folder                                |
| ------- | ------------------------------------- |
| Linux   | `~/.config/icmpx`                     |
| macOS   | `~/Library/Application Support/icmpx` |
| Windows | `%APPDATA%\icmpx`                     |

Built on [ardor](https://pypi.org/project/pyardor/).
