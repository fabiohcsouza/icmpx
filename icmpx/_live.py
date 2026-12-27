"""The command line's live tables, drawn by tuitela below the prompt: the scrollback and the last frame stay."""

from __future__ import annotations

import math
import os
import sys
from functools import lru_cache, partial
from typing import TYPE_CHECKING, Any, NamedTuple, TypeVar, cast

from tuitela import (
    THEMES,
    App,
    AppKeys,
    Model,
    Quit,
    Resize,
    Row,
    Sparkline,
    Spinner,
    Style,
    Table,
    Text,
    Update,
    fx,
    render,
)
from tuitela.render.style import sgr

from ._mtr import MAX_TRAIL, TIMES, Mtr, label
from .tui import store

if TYPE_CHECKING:
    from collections.abc import Callable, Collection, Generator, Iterator
    from pathlib import Path

    from ._models import Hop

Shot = TypeVar("Shot")
GAP = 2  # columns between the table's columns
TTL_WIDTH = 2
MTR_TIME_WIDTH = 6  # one decimal, and room for the names at 80 columns
TRACE_TIME_WIDTH = 7
TREND_FROM = 100  # terminal columns from which the MTR table has the trend


class Sheet(NamedTuple):
    status: str
    columns: tuple[tuple[str, int], ...]  # (title, width) of the columns after the host
    rows: tuple[tuple[int, str, str | None, tuple[Any, ...]], ...]  # TTL, address, name, the other cells


class Live(Model):
    shot: Any = None  # the latest snapshot
    running: bool = True
    error: Exception | None = None
    width: int = 80
    height: int = 24
    grid: Any = "none"  # this and the spinner: as saved in the terminal UI's Look
    spinner: Any = "dots"


update = Update()


@update.key("ctrl+c")
@update.key("q")
@update.key("esc")
def stop(m: Live) -> Live:
    raise Quit(m.set(running=False))


@update.on(Resize)
def resized(m: Live, msg: Resize) -> Live:
    return m.set(width=msg.width, height=msg.height)


def got(m: Live, shot: Any) -> Live:
    return m.set(shot=shot)


def ended(m: Live, error: Exception | None) -> Live:
    raise Quit(m.set(running=False, error=error))


def _job(steps: Iterator[Any]) -> Generator[Any, None, Exception | None]:
    """`steps`, its network error returned: the caller raises it again with its type."""
    try:
        yield from steps
    except (OSError, ValueError) as exc:
        return exc
    return None


def _build(sheet: Sheet, rows: list[Any], host: int, grid: Any, **options: Any) -> Table:
    titles, widths = zip(*sheet.columns, strict=True)
    return Table(rows, columns=("", "Host", *titles), widths=(TTL_WIDTH, host, *widths), gap=GAP, grid=grid, **options)


def _chrome(sheet: Sheet, grid: str) -> tuple[int, int, int]:
    """What tuitela draws around the cells with `grid`: the columns besides the host's, the rows of a table of one
    hop and the rows each other hop adds."""
    cells = ("",) * (len(sheet.columns) + 2)
    (width, one), (_, two) = (_build(sheet, [cells] * n, 1, grid).measure(sys.maxsize) for n in (1, 2))
    return width - 1, one, two - one


def _lines(m: Live, sheet: Sheet, grid: str) -> int:
    """Hops the table holds under the status. One line stays free: a frame as tall as the terminal scrolls, and
    leaves a copy of itself in the scrollback."""
    _, one, step = _chrome(sheet, grid)
    return max(1, (m.height - 2 - one) // step + 1)


def _grid(m: Live, sheet: Sheet) -> Any:
    """The saved grid, unless the terminal has no row for it or it is what would cut an address."""
    width, one, _ = _chrome(sheet, m.grid)
    longest = max((len(addr) for _, addr, _, _ in sheet.rows), default=0)
    return m.grid if one <= m.height - 2 and longest <= m.width - width else "none"


def _plan(m: Live, draw: Callable[[Any, int], Sheet]) -> tuple[Sheet, Any]:
    """What to draw and with which grid: a grid that does not fit drops the trend of a wide terminal first."""
    sheet = draw(m.shot, m.width)
    for candidate in (sheet, draw(m.shot, min(m.width, TREND_FROM - 1))):
        if _grid(m, candidate) == m.grid:
            return candidate, m.grid
    return sheet, "none"


def fits(m: Live, sheet: Sheet) -> bool:
    """The whole table is on screen, under the status and the header, with no address cut."""
    grid = _grid(m, sheet)
    room = m.width - _chrome(sheet, grid)[0]
    return len(sheet.rows) <= _lines(m, sheet, grid) and all(len(addr) <= room for _, addr, _, _ in sheet.rows)


def _table(m: Live, sheet: Sheet, grid: str) -> Table:
    room = m.width - _chrome(sheet, grid)[0]
    names = [name if len(name := label(addr, host)) <= room else addr for _, addr, host, _ in sheet.rows]
    rows = [
        (str(ttl), Text(name, style="$muted" if name == "*" else None), *cells)
        for (ttl, _, _, cells), name in zip(sheet.rows, names, strict=True)
    ]
    host = min(room, max(map(len, names), default=4))
    align = ("right", "left", *("left" if title == "Trend" else "right" for title, _ in sheet.columns))
    return _build(sheet, rows, host, grid, align=align, selected_style="")


def view(m: Live, *, title: str, draw: Callable[[Any, int], Sheet]) -> Iterator[Any]:
    sheet, grid = _plan(m, draw)
    mark = Spinner(kind=m.spinner) if m.running else Text("●", style="$error" if m.error else "$success")
    hint = " · ctrl+c stops" if m.running else ""
    yield Row(mark, Text(title, style="bold"), Text(sheet.status + hint, style="$muted", wrap=False), gap=1)
    if m.running or fits(m, sheet):
        yield _table(m, sheet._replace(rows=sheet.rows[-_lines(m, sheet, grid) :]), grid)


def make(
    title: str, steps: Iterator[Any], first: Any, draw: Callable[[Any, int], Sheet], theme: str = "", **looks: Any
) -> App:
    job = fx.work(partial(_job, steps), own_thread=True, on_progress=got, on_done=ended)
    keys = AppKeys(quit=(), theme=None, help=None, palette=None)
    model = Live(shot=first, **{key: looks[key] for key in ("grid", "spinner") if key in looks})
    return App(model, update, partial(view, title=title, draw=draw), init=job, keys=keys, theme=theme or "tokyo-night",
               inline=True, background=False)  # fmt: skip


def follow(title: str, steps: Iterator[Shot], first: Shot, draw: Callable[[Shot, int], Sheet]) -> tuple[Shot, bool]:
    """Draw each snapshot of `steps` until they end or ctrl+c. The last one, and whether it is whole on screen."""
    theme, looks = store.saved_look(store.path())
    final = make(title, steps, first, draw, theme, **looks).run()
    if final.error is not None:
        raise final.error
    shot = cast("Shot", final.shot)
    return shot, fits(final, _plan(final, draw)[0])


# ------------------------------------------------------------ what each command shows


def _loss(percent: float) -> Text:
    return Text(f"{percent:.0f}%", style="$error" if percent == 100 else "$warning" if percent else None)


def _spark(rtts: Collection[float | None], **layout: Any) -> Sparkline:
    return Sparkline([math.nan if v is None else v for v in rtts], **layout)


def trend(rtts: Collection[float | None]) -> str:
    """The MTR table's trend as plain text: a bar per reply, a gap for a lost one."""
    return render(_spark(rtts), len(rtts), 1).lines()[0]


@lru_cache(maxsize=1)  # asked for on every reply of a ping, and the file may be large
def _saved_theme(file: Path) -> str:
    return store.saved_look(file)[0]


def colored(line: str) -> str:
    """`line` in the primary color of the theme saved in the terminal UI, or as it is."""
    theme = _saved_theme(store.path())
    if not theme or (sys.platform == "win32" and "WT_SESSION" not in os.environ):  # the old console prints the codes
        return line
    start = sgr(Style(fg=THEMES[theme].primary).cell)
    return line if start == sgr(Style().cell) else f"{start}{line}{sgr(Style().cell)}"  # the same with NO_COLOR


def mtr_sheet(mtr: Mtr, width: int, *, count: int) -> Sheet:
    trend = width >= TREND_FROM
    columns = (
        ("Loss", 4),
        ("Sent", 4),
        *((title, MTR_TIME_WIDTH) for title in TIMES),
        *((("Trend", MAX_TRAIL),) * trend),
    )
    rows = []
    for ttl, hop in mtr.hops:
        spark = _spark(hop.trail, width=MAX_TRAIL)
        cells = (_loss(hop.stats.loss), str(hop.stats.sent), *hop.times, *((spark,) * trend))
        rows.append((ttl, hop.addr, hop.host, cells))
    reached = f" · target at hop {mtr.end}" if mtr.end is not None else ""
    return Sheet(f"round {mtr.round}/{count}{reached}", columns, tuple(rows))


def trace_sheet(hops: tuple[Hop, ...], _width: int, *, probes: int) -> Sheet:
    columns = tuple((f"rtt {i}", TRACE_TIME_WIDTH) for i in range(1, probes + 1))
    rows = tuple(
        (h.ttl, h.addr or "*", h.hostname, tuple("*" if r.rtt is None else f"{r.rtt:.2f}" for r in h.replies))
        for h in hops
    )
    return Sheet(f"{len(hops)} hop{'s' * (len(hops) != 1)}", columns, rows)
