"""The live tables of `icmpx mtr` and `icmpx trace`, driven headless: no network."""

from __future__ import annotations

import json
from functools import partial
from types import SimpleNamespace
from typing import TYPE_CHECKING, Any

import pytest
from tuitela import Col, render
from tuitela.testing import Tester

from icmpx import Client, Hop, Reply, _live
from icmpx.__main__ import main
from icmpx._live import Live, fits, make, mtr_sheet, trace_sheet, view
from icmpx._mtr import Mtr, MtrHop
from icmpx.tui import store

if TYPE_CHECKING:
    from collections.abc import Iterator
    from pathlib import Path

TARGET = "192.0.2.9"


def hop(addr: str, host: str | None = None, rtt: float | None = 10.0) -> MtrHop:
    return MtrHop(addr, host).add(Reply(TARGET, 1, rtt=rtt), dns=False)


def shot(*hops: MtrHop) -> Mtr:
    return Mtr(1, tuple(enumerate(hops, 1)), len(hops))


def drive(steps: Iterator[Mtr], size: tuple[int, int] = (80, 24)) -> Tester:
    return Tester(make("host", steps, Mtr(), partial(mtr_sheet, count=1)), size, cmds=True)


def test_the_last_frame_keeps_the_table_and_says_how_it_ended() -> None:
    t = drive(iter([shot(hop("192.0.2.1")), shot(hop("192.0.2.1"), hop(TARGET, "a.example"))]))

    screen = t.screen()
    assert "round 1/1 · target at hop 2" in screen
    assert f"a.example ({TARGET})" in screen
    assert not t.model.running
    assert "ctrl+c" not in screen


def test_a_name_that_does_not_fit_gives_way_to_its_address() -> None:
    screen = drive(iter([shot(hop(TARGET, "a-very-long-name.of-a-router.example"))])).screen()

    assert TARGET in screen
    assert "a-very" not in screen


@pytest.mark.parametrize(("addr", "size"), [("2001:db8:1111:2222:3333:4444:5555:6666", (80, 24)), (TARGET, (80, 3))])
def test_a_table_that_does_not_fit_is_left_to_the_plain_text(addr: str, size: tuple[int, int]) -> None:
    t = drive(iter([shot(hop("192.0.2.1"), hop(addr))]), size)

    assert not fits(t.model, mtr_sheet(t.model.shot, size[0], count=1))
    assert "Host" not in t.screen()


def test_a_wide_terminal_adds_the_trend() -> None:
    steps = [shot(hop(TARGET), hop(TARGET, rtt=None))]
    assert "Trend" in drive(iter(steps), (110, 24)).screen()
    assert "Trend" not in drive(iter(steps)).screen()


def test_a_network_error_ends_the_table_and_is_kept() -> None:
    def steps() -> Iterator[Mtr]:
        yield shot(hop("192.0.2.1"))
        raise OSError("Network is unreachable")

    t = drive(steps())
    assert isinstance(t.model.error, OSError)
    assert "192.0.2.1" in t.screen()


def test_trace_shows_each_probe_of_a_hop() -> None:
    hops = (Hop(1, (Reply(TARGET, 1, addr=TARGET, rtt=1.25), Reply(TARGET, 2), Reply(TARGET, 3))),)
    t = Tester(make("host", iter([hops]), (), partial(trace_sheet, probes=3)), (80, 24), cmds=True)

    assert t.screen().splitlines()[2].split() == ["1", TARGET, "1.25", "*", "*"]


# ------------------------------------------------------------ the Look saved in the terminal UI

GRIDS = ("none", "header", "lines", "full", "rounded")


def frame(width: int, height: int, grid: str, *hops: MtrHop) -> list[str]:
    """The rows a running table takes."""
    model = Live(shot=shot(*hops), width=width, height=height, grid=grid)
    draw = partial(mtr_sheet, count=1)
    return "\n".join(render(Col(*view(model, title="host", draw=draw)), width, 60).lines()).rstrip().splitlines()


@pytest.mark.parametrize("grid", GRIDS)
@pytest.mark.parametrize("height", range(3, 16))
def test_every_grid_leaves_the_terminal_a_free_row(grid: str, height: int) -> None:
    rows = frame(110, height, grid, *[hop(f"192.0.2.{i}") for i in range(1, 9)])

    assert len(rows) <= max(3, height - 1)  # 3: the status, the header and a hop, whatever the terminal


def test_the_saved_grid_is_drawn_and_counted_in_what_fits() -> None:
    hops = [hop(f"192.0.2.{i}") for i in range(1, 5)]

    assert frame(100, 30, "rounded", *hops)[1].startswith("╭")
    for height, whole in ((13, True), (12, False)):  # the status, 4 hops in 11 rows and a free one
        model = Live(width=100, height=height, grid="rounded")
        assert fits(model, mtr_sheet(shot(*hops), 100, count=1)) == whole


def test_a_grid_never_costs_an_address() -> None:
    addr = "198.51.100.200"

    rows = frame(80, 24, "full", hop(addr))

    assert addr in "".join(rows)
    assert not rows[1].startswith("┌")


def test_a_wide_terminal_gives_up_the_trend_before_the_grid() -> None:
    rows = frame(104, 24, "full", hop("2001:db8:1111:2222:3333:4444:5555"))

    assert rows[1].startswith("┌")
    assert "Trend" not in "".join(rows)


def command(monkeypatch: pytest.MonkeyPatch) -> tuple[str, list[Any]]:
    """`icmpx mtr` as in a terminal: its last frame and that frame's styles."""
    apps: list[Tester] = []

    def driven(*args: Any, **looks: Any) -> SimpleNamespace:
        app = make(*args, **looks)
        return SimpleNamespace(run=lambda: apps.append(Tester(app, (80, 24), cmds=True)) or apps[0].model)

    def probe(_: Client, target: str, **__: object) -> Reply:
        return Reply(target, 1, addr=target, rtt=1.0, type=0)

    monkeypatch.setattr(Client, "probe", probe)
    monkeypatch.setattr(_live, "make", driven)
    monkeypatch.setattr("icmpx.__main__._on_terminal", lambda: True)
    assert main(["mtr", TARGET, "-n", "-c", "1", "-i", "0"]) == 0
    return apps[0].screen(), apps[0].app._last.styles


def save_file(content: str) -> Path:
    file = store.path()
    file.parent.mkdir(parents=True)
    file.write_text(content, encoding="utf-8")
    return file


def test_the_command_takes_the_saved_look_and_leaves_the_text_as_the_terminal_has_it(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    content = json.dumps({"theme": "light", "looks": {"grid": "rounded", "spinner": "line", "icons": "ascii"}})
    file = save_file(content)

    screen, styles = command(monkeypatch)

    assert "╭" in screen
    lines = screen.splitlines()
    row = next(i for i, line in enumerate(lines) if TARGET in line and "│" in line)
    cell = styles[row * 80 + lines[row].index(TARGET)]
    assert cell[:2] == (None, None)  # a light theme on a dark terminal: the address stays the terminal's color
    assert file.read_text(encoding="utf-8") == content


@pytest.mark.parametrize("content", [None, "{broken", '{"theme": "no", "looks": {"grid": "zigzag"}}'])
def test_the_command_without_a_saved_look_is_as_before(content: str | None, monkeypatch: pytest.MonkeyPatch) -> None:
    if content is not None:
        save_file(content)

    screen, _ = command(monkeypatch)

    assert screen.splitlines()[1].split()[:3] == ["Host", "Loss", "Sent"]
    assert "─" not in screen
    assert store.path().exists() == (content is not None)
