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

## What you can do

| To                               | Use                                                                   |
| -------------------------------- | --------------------------------------------------------------------- |
| ping up to 10 hosts side by side | a Ping tab, hosts separated by spaces                                 |
| see the route to a host          | a Traceroute tab                                                      |
| watch loss and latency per hop   | an MTR tab                                                            |
| change a run                     | interval, timeout, payload, hops, probes and names in the request bar |
| keep a target at hand            | `alt+s` pins it to the sidebar                                        |
| run something again              | open a recent run in the sidebar                                      |
| take the results with you        | `ctrl+s` saves `.txt`, `.csv` and `.svg`                              |
| find any action                  | `ctrl+p`                                                              |
| change the appearance            | `ctrl+t` for the theme, `f3` for everything else                      |

## Traceroute

One row per hop, with the three probes. `*` is a probe with no answer.

=== "Dark"

    ![Terminal UI: traceroute to www.example.com, five hops](assets/images/tui-trace-dark.svg)

=== "Light"

    ![Terminal UI: traceroute to www.example.com, five hops](assets/images/tui-trace-light.svg)

## Command palette

`ctrl+p` lists every action with its key. Type to filter, `enter` runs it.

=== "Dark"

    ![Terminal UI: the command palette](assets/images/tui-palette-dark.svg)

=== "Light"

    ![Terminal UI: the command palette](assets/images/tui-palette-light.svg)

## Look

`f3` changes theme, borders, tabs, inputs, table lines, spinner, icons, spacing and color depth, and the screen follows as you go.

=== "Dark"

    ![Terminal UI: the Look dialog](assets/images/tui-look-dark.svg)

=== "Light"

    ![Terminal UI: the Look dialog](assets/images/tui-look-light.svg)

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
