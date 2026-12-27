from pathlib import Path

import pytest
from tuitela import look


@pytest.fixture(autouse=True)
def home(monkeypatch: pytest.MonkeyPatch, tmp_path_factory: pytest.TempPathFactory) -> Path:
    """No test sees the real settings file: the commands read it."""
    folder = tmp_path_factory.mktemp("home")
    for name in ("HOME", "USERPROFILE", "XDG_CONFIG_HOME", "APPDATA"):
        monkeypatch.setenv(name, str(folder))
    return folder


@pytest.fixture(autouse=True)
def default_look() -> None:
    """tuitela's look is global: what one test picks must not reach the next."""
    look.set(theme="tokyo-night", border="square", solid=False, input="plain", tabs="line", grid="header",
             spinner="dots")  # fmt: skip
