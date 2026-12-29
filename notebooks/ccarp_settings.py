"""The one setting every CCAR-P notebook reads for model selection and run mode.

No model ID appears in lesson prose, listings or notebook cells. A live cell, when
a reader opts in, asks this module which model to call. Change the model in one
place: set CCARP_MODEL in the environment, or edit DEFAULT_MODEL below.

Runs are offline by default. A live path runs only when CCARP_LIVE=1 is set and
the Anthropic SDK can find credentials in the environment (for example after
`ant auth login`, or with ANTHROPIC_API_KEY set). A live listing first calls
load_env(), which copies settings from a .env file beside this module into the
environment of the running notebook. Nothing here prints a key or writes it to disk.
Never commit .env: .env.example is the version to share.
"""
import os
from pathlib import Path

DEFAULT_MODEL = "claude-opus-5-5"
MODEL_ENV = "CCARP_MODEL"
LIVE_ENV = "CCARP_LIVE"
ENV_FILE = Path(__file__).resolve().with_name(".env")


def load_env(path=ENV_FILE):
    """Read NAME=value lines from .env. A variable that is already set wins. No file is fine."""
    if not path.is_file():
        return
    for line in path.read_text(encoding="utf-8").splitlines():
        name, separator, value = line.partition("=")
        name, value = name.strip(), value.strip().strip("\"'")
        if separator and value and not name.startswith("#"):
            os.environ.setdefault(name, value)


def model():
    """The model ID a live cell should call."""
    return os.environ.get(MODEL_ENV) or DEFAULT_MODEL


def live_enabled():
    """True only when the reader has opted in to live calls."""
    return os.environ.get(LIVE_ENV) == "1"


def mode():
    return "live (opted in)" if live_enabled() else "offline replay (default)"
