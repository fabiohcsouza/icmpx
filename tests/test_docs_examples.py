"""Run every Python example of the documentation site against 127.0.0.1."""

from __future__ import annotations

import inspect
import os
import re
import runpy
import textwrap
from pathlib import Path

import pytest

import icmpx

DOCS = Path(__file__).parent.parent / "docs"
FENCE = re.compile(r"^( *)```python\n(.*?)^\1```$", re.MULTILINE | re.DOTALL)
EXAMPLES = [
    pytest.param(textwrap.dedent(match[2]), id=f"{page.relative_to(DOCS).as_posix()}-{n}")
    for page in sorted(DOCS.rglob("*.md"))
    for n, match in enumerate(FENCE.finditer(page.read_text(encoding="utf-8")), 1)
    if page.name != "examples.md"  # its blocks are the files of examples/, checked and run below
] + [
    pytest.param(textwrap.dedent(match[2]), id=f"docstring-{name}")
    for name in icmpx.__all__
    for match in FENCE.finditer(inspect.getdoc(getattr(icmpx, name)) or "")
]


@pytest.fixture(scope="module")
def icmp_socket() -> None:
    try:
        icmpx.probe("127.0.0.1")
    except icmpx.SocketPermissionError:
        if os.environ.get("CI") is not None:
            raise
        pytest.skip("no permission to open an ICMP socket")


def test_the_pages_have_examples() -> None:
    assert EXAMPLES


@pytest.mark.parametrize("language", ["", "pt-BR"])
def test_the_api_page_names_every_public_object(language: str) -> None:
    text = (DOCS / language / "api.md").read_text(encoding="utf-8")
    assert [name for name in icmpx.__all__ if f"`{name}`" not in text] == []


@pytest.mark.usefixtures("icmp_socket")
@pytest.mark.parametrize("code", EXAMPLES)
def test_example_runs(code: str, monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    for host in ("1.1.1.1", "8.8.8.8"):
        code = code.replace(host, "127.0.0.1")
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr("sys.argv", ["example.py", "127.0.0.1"])
    monkeypatch.setattr("time.sleep", lambda _: None)
    script = tmp_path / "example.py"
    script.write_text(code, encoding="utf-8")
    status: str | int | None = 0
    try:
        runpy.run_path(str(script), run_name="__main__")
    except SystemExit as exit_:
        status = exit_.code
    assert status == 0


EXAMPLES_DIR = Path(__file__).parent.parent / "examples"
SCRIPT_BLOCK = re.compile(r'^```python title="examples/([a-z]+\.py)"\n(.*?)^```$', re.MULTILINE | re.DOTALL)


@pytest.mark.parametrize("language", ["", "pt-BR"])
def test_the_examples_page_shows_the_files_as_they_are(language: str) -> None:
    shown = dict(SCRIPT_BLOCK.findall((DOCS / language / "examples.md").read_text(encoding="utf-8")))
    assert shown == {path.name: path.read_text(encoding="utf-8") for path in EXAMPLES_DIR.glob("*.py")}


@pytest.mark.usefixtures("icmp_socket")
@pytest.mark.parametrize(("name", "stops"), [("ping.py", False), ("traceroute.py", False), ("monitor.py", True)])
def test_the_scripts_of_the_examples_run(name: str, stops: bool, monkeypatch: pytest.MonkeyPatch) -> None:
    """Each script takes the host as an argument; monitor runs until Ctrl+C, here the end of a round."""

    def sleep(_: float) -> None:
        if stops:
            raise KeyboardInterrupt

    monkeypatch.setattr("sys.argv", [name, "127.0.0.1"])
    monkeypatch.setattr("time.sleep", sleep)
    runpy.run_path(str(EXAMPLES_DIR / name), run_name="__main__")
