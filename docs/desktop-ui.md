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

## What you can do

| To                               | Use                                                      |
| -------------------------------- | -------------------------------------------------------- |
| ping up to 10 hosts side by side | a Ping tab, hosts separated by spaces                    |
| see the route to a host          | a Traceroute tab                                         |
| watch loss and latency per hop   | an MTR tab                                               |
| change a run                     | the options button next to the target                    |
| compare two runs                 | drag a tab to the side to split the window               |
| keep a target at hand            | File, Save target                                        |
| see an old run                   | click it under Recent                                    |
| take the results with you        | File: Export results as CSV, Save chart or window as PNG |
| find any action                  | `Ctrl+K`                                                 |
| change the appearance            | the theme button and the palette button of the header    |
| see the route as a picture       | Map, on a Traceroute or MTR tab                          |
| know when a host goes quiet      | a system notification during a ping                      |

## Traceroute

One row per hop, with the name and the three probes. `*` is a probe with no answer.

=== "Light"

    ![Desktop UI: traceroute to www.example.com, five hops](assets/images/desktop-trace-light.png)

=== "Dark"

    ![Desktop UI: traceroute to www.example.com, five hops](assets/images/desktop-trace-dark.png)

## Route map

=== "Light"

    ![Desktop UI: the route map of an MTR run](assets/images/desktop-map-light.png)

=== "Dark"

    ![Desktop UI: the route map of an MTR run](assets/images/desktop-map-dark.png)

Map draws each hop as a card: green without loss, red with loss, plain when the hop is silent. Drag to move, `Ctrl` and the wheel to zoom.

## Notifications

When a host of a ping misses three replies in a row, the system shows a notification, with a Stop ping button on Windows and Linux, and another one when the host is back. Turn it off in Settings.

In a narrow window the open sidebar hides; the sidebar button brings its icons back.

## Command palette

`Ctrl+K` finds open tabs, recent runs and every menu command.

=== "Light"

    ![Desktop UI: the command palette](assets/images/desktop-palette-light.png)

=== "Dark"

    ![Desktop UI: the command palette](assets/images/desktop-palette-dark.png)

## Settings

What a new tab starts with: timeout, payload, interval, hops, probes per hop, host names and theme.

=== "Light"

    ![Desktop UI: the settings dialog](assets/images/desktop-settings-light.png)

=== "Dark"

    ![Desktop UI: the settings dialog](assets/images/desktop-settings-dark.png)

## Keys

| Key                         | Action                              |
| --------------------------- | ----------------------------------- |
| `Enter`                     | start, from the target field        |
| `Ctrl+K`                    | command palette                     |
| `n`                         | new tab                             |
| `s`                         | start or stop the current tab       |
| `1`..`9`                    | go to a tab                         |
| `w`, `Ctrl+W`               | close the current tab               |
| `Ctrl+B`                    | collapse the sidebar to icons       |
| `,`                         | settings                            |
| `Ctrl+Q`                    | quit                                |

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
