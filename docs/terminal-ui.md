# Terminal UI

Ping, Traceroute and MTR in tabs that run side by side.

```bash
icmpx
```

=== "Dark"

    ![Terminal UI, tokyo-night theme: ping to three hosts](assets/images/tui-ping-dark.svg)

=== "Light"

    ![Terminal UI, catppuccin-latte theme: ping to three hosts](assets/images/tui-ping-light.svg)

## The screen

Each tab has a request bar (tool, target, options, Start), a status line, a chart and a table.
The header has the sidebar button, the command palette, how many tabs are running and the theme picker.
The sidebar has New tab, pinned targets, recent runs, Theme, Look, Settings and Keys.
`ctrl+b` folds it to icons in a terminal of 120 columns by 30 rows or more, and hides it in a smaller one.

A Ping tab takes up to 10 hosts, separated by spaces. Up to 9 tabs can be open.

=== "Dark"

    ![Terminal UI: MTR with loss and latency per hop](assets/images/tui-mtr-dark.svg)

=== "Light"

    ![Terminal UI, light theme: MTR with loss and latency per hop](assets/images/tui-mtr-light.svg)

## Keys

| Key                     | Action                                                    |
| ----------------------- | --------------------------------------------------------- |
| `enter`                 | start, from the target field                              |
| `ctrl+r`                | start or stop the open tab                                |
| `esc`                   | stop a running tool; close a dialog                       |
| `alt+p` `alt+t` `alt+m` | new Ping, Traceroute or MTR tab                           |
| `ctrl+o`                | change the tool of a tab that has not run                 |
| `alt+w`                 | close the tab                                             |
| `alt+1`..`9`            | go to a tab                                               |
| `ctrl+pgdn` `ctrl+pgup` | next or previous tab                                      |
| `ctrl+b`                | open or fold the sidebar; `enter` opens a recent run      |
| `alt+s`                 | pin or unpin the target                                   |
| `alt+h`                 | clear the history                                         |
| `ctrl+s`                | save a report of the last run (`.txt`, `.csv` and `.svg`) |
| `ctrl+l`                | clear the results                                         |
| `f10`                   | menu bar                                                  |
| `ctrl+p`                | command palette                                           |
| `ctrl+t`                | theme picker                                              |
| `f1`                    | keys                                                      |
| `f2`                    | settings: the defaults of a new tab                       |
| `f3`                    | look: theme, borders, tabs, inputs, icons, spacing        |
| `ctrl+q`, `ctrl+c`      | quit                                                      |

## Themes and history

There are 13 themes (`ctrl+t`): tokyo-night, catppuccin-mocha, gruvbox, nord, light, rose-pine, dracula,
kanagawa, everforest, solarized-dark, solarized-light, catppuccin-latte and one-dark.

The icons (`f3`) are large, small or ascii, which draws the sidebar, the header and the marks of the app in
plain ASCII. `icmpx trace` and `icmpx mtr` follow the saved theme, spinner and table lines.

Settings, theme, look and history are kept between runs, in `tui.json`:

| System  | Folder                                |
| ------- | ------------------------------------- |
| Linux   | `~/.config/icmpx`                     |
| macOS   | `~/Library/Application Support/icmpx` |
| Windows | `%APPDATA%\icmpx`                     |

`ctrl+s` writes the report in the folder where icmpx runs.
Built on [tuitela](https://pypi.org/project/tuitela/).
