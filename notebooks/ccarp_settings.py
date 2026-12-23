"""The one setting every CCAR-P notebook reads for model selection and run mode.

No model ID appears in lesson prose, listings or notebook cells. A live cell, when
a reader opts in, asks this module which model to call. Change the model in one
place: set CCARP_MODEL in the environment, or edit DEFAULT_MODEL below.

Runs are offline by default. A live path runs only when CCARP_LIVE=1 is set and
the Anthropic SDK can find credentials in the environment (for example after
`ant auth login`, or with ANTHROPIC_API_KEY set). Nothing here reads or stores a key.
"""
import os

DEFAULT_MODEL = "claude-opus-5-5"
MODEL_ENV = "CCARP_MODEL"
LIVE_ENV = "CCARP_LIVE"


def model():
    """The model ID a live cell should call."""
    return os.environ.get(MODEL_ENV) or DEFAULT_MODEL


def live_enabled():
    """True only when the reader has opted in to live calls."""
    return os.environ.get(LIVE_ENV) == "1"


def mode():
    return "live (opted in)" if live_enabled() else "offline replay (default)"
