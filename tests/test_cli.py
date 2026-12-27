import re
import sys
from collections.abc import Iterator
from typing import Any

import pytest
from tuitela import look
from tuitela.render.style import set_color_mode

from icmpx import Client, Hop, Reply
from icmpx.__main__ import main
from icmpx.tui import store

TARGET = "192.0.2.9"


def answer(monkeypatch: pytest.MonkeyPatch, rounds: list[list[str | None]]) -> list[int]:
    """Client.probe answers from `rounds`: who replies at each TTL, None for a timeout. Returns the TTLs probed."""
    probed: list[int] = []

    def probe(self: Client, target: str, *, ttl: int, size: int = 0) -> Reply:
        probed.append(ttl)
        path = rounds[probed.count(1) - 1]
        addr = path[ttl - 1] if ttl <= len(path) else None
        if addr is None:
            return Reply(target, 1)
        return Reply(target, 1, addr=addr, rtt=10.0, ttl=60, type=0 if addr == target else 11, code=0)

    monkeypatch.setattr(Client, "probe", probe)
    return probed


def mtr(*args: str) -> int:
    return main(["mtr", TARGET, "-n", "-i", "0", *args])


def test_mtr_reports_loss_per_hop(monkeypatch, capsys) -> None:
    probed = answer(monkeypatch, [["192.0.2.1", None, TARGET], ["192.0.2.1", None, None]])
    assert mtr("-c", "2") == 0
    rows = [line.split()[:4] for line in capsys.readouterr().out.splitlines()[1:]]
    assert rows == [["1", "192.0.2.1", "0%", "2"], ["2", "*", "100%", "2"], ["3", TARGET, "50%", "2"]]
    assert probed == [1, 2, 3, 1, 2, 3]  # a lost answer of the target does not send the round deeper


def test_mtr_drops_the_hops_past_the_target(monkeypatch, capsys) -> None:
    answer(monkeypatch, [["192.0.2.1", None], ["192.0.2.1", TARGET]])
    assert mtr("-c", "2", "-m", "5") == 0
    assert len(capsys.readouterr().out.splitlines()) == 3  # header and two hops


def test_mtr_follows_a_route_that_grew(monkeypatch, capsys) -> None:
    answer(monkeypatch, [["192.0.2.1", TARGET], ["192.0.2.1", "192.0.2.2", TARGET]])
    assert mtr("-c", "2") == 0
    rows = [line.split()[:2] for line in capsys.readouterr().out.splitlines()[1:]]
    assert rows == [["1", "192.0.2.1"], ["2", "192.0.2.2"], ["3", TARGET]]


def test_mtr_fails_when_the_target_never_answers(monkeypatch) -> None:
    answer(monkeypatch, [["192.0.2.1", None, None]])
    assert mtr("-c", "1", "-m", "3") == 1


def test_mtr_prints_the_table_when_interrupted(monkeypatch, capsys) -> None:
    answer(monkeypatch, [["192.0.2.1", TARGET]])

    def interrupt(_: float) -> None:
        raise KeyboardInterrupt

    monkeypatch.setattr("icmpx.__main__.time.sleep", interrupt)
    assert mtr("-c", "5") == 0
    assert TARGET in capsys.readouterr().out


def test_trace_prints_the_hops_found_before_an_interruption(monkeypatch, capsys) -> None:
    def hops(self: Client, *_: object, **__: object) -> Iterator[Hop]:
        yield Hop(1, (Reply(TARGET, 1, addr="192.0.2.1", rtt=1.0, type=11),))
        raise KeyboardInterrupt

    monkeypatch.setattr(Client, "hops", hops)
    assert main(["trace", TARGET]) == 1
    assert "192.0.2.1" in capsys.readouterr().out


def ping(monkeypatch: pytest.MonkeyPatch, terminal: bool) -> int:
    rtts = iter((5.0, None, 10.0))
    monkeypatch.setattr(Client, "ping", lambda *_, **__: [Reply(TARGET, 1, addr=TARGET, rtt=next(rtts), type=0)])
    monkeypatch.setattr("icmpx.__main__._on_terminal", lambda: terminal)
    return main(["ping", TARGET, "-c", "3", "-i", "0"])


def test_ping_keeps_every_reply_above_its_trend(monkeypatch, capsys) -> None:
    assert ping(monkeypatch, terminal=True) == 0
    lines = [line.rsplit("\r", 1)[-1].rstrip() for line in capsys.readouterr().out.split("\n")]
    assert [line.split()[0] for line in lines[:4]] == [TARGET, TARGET, TARGET, "Trend"]
    assert lines[3] == "Trend  ▄ █"
    assert lines[4].startswith("3 sent, 2 received")


def test_a_piped_ping_has_no_trend(monkeypatch, capsys) -> None:
    ping(monkeypatch, terminal=False)
    out = capsys.readouterr().out
    assert "Trend" not in out
    assert "\r" not in out


@pytest.mark.parametrize(("mode", "colored"), [("truecolor", True), ("none", False)])
def test_ping_colors_its_trend_with_the_saved_theme(mode: Any, colored: bool, monkeypatch, capsys) -> None:
    monkeypatch.setattr(sys, "platform", "linux")  # before store.path(): it depends on the platform
    store.path().parent.mkdir(parents=True)
    store.path().write_text('{"theme": "nord"}', encoding="utf-8")
    before = look.colors
    set_color_mode(mode)  # "none" is what NO_COLOR gives
    try:
        ping(monkeypatch, terminal=True)
    finally:
        set_color_mode(before)

    out = capsys.readouterr().out
    assert ("\x1b[0;38;2;136;192;208m" in out) == colored  # nord's primary
    plain = re.sub(r"\x1b\[[0-9;]*m", "", out)
    lines = plain.split("\n")
    assert lines[3].rsplit("\r", 1)[-1].rstrip() == "Trend  ▄ █"
    for line in lines[1:4]:  # each reply covers the trend it is written over
        before_it, _, reply = line.rpartition("\r")
        assert len(reply) >= len(before_it.rpartition("\r")[2])


def test_a_piped_ping_does_not_import_the_terminal_library(monkeypatch) -> None:
    for name in ("tuitela", "icmpx._live"):
        monkeypatch.setitem(sys.modules, name, None)  # importing it would raise
    assert ping(monkeypatch, terminal=False) == 0
