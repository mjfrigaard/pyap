"""Shared fixtures for the pyap tests (pytest loads this file automatically)."""

import logging
from pathlib import Path

import matplotlib
import matplotlib.pyplot as plt
import pandas as pd
import pytest

from pyap.datasets import load_movies

matplotlib.use("Agg")  # draw to memory: no window, works on a server

DATA = Path(__file__).parent / "data"


@pytest.fixture(autouse=True)
def close_figures():
    """Close every matplotlib figure after each test (no `plt.close()` calls)."""
    yield
    plt.close("all")


class PyapLog:
    """The `pyap` records that `caplog` captured (other loggers are left out).

    `caplog` captures every logger. With `--log-level=DEBUG` that includes
    matplotlib's font search, so the tests read only the `pyap` records.
    """

    def __init__(self, caplog: pytest.LogCaptureFixture) -> None:
        self._caplog = caplog

    @property
    def records(self) -> list[logging.LogRecord]:
        return [
            r
            for r in self._caplog.records
            if r.name == "pyap" or r.name.startswith("pyap.")
        ]

    @property
    def tuples(self) -> list[tuple[str, int, str]]:
        """`(logger name, level number, message)` for each record."""
        return [(r.name, r.levelno, r.getMessage()) for r in self.records]

    def clear(self) -> None:
        self._caplog.clear()


@pytest.fixture
def pyap_log(caplog: pytest.LogCaptureFixture):
    """Capture the records of every `pyap` logger, from DEBUG up.

    `caplog` collects records without any logging setup, so the test sees
    what the code logs even though `import pyap` only adds a `NullHandler`.
    """
    with caplog.at_level(logging.DEBUG, logger="pyap"):
        yield PyapLog(caplog)


@pytest.fixture
def var_inputs() -> dict:
    """What `var_input_server()` returns for the app's starting dropdowns."""
    return {"x": "critics_score", "y": "audience_score", "z": "mpaa_rating"}


@pytest.fixture
def aes_inputs() -> dict:
    """What `aes_input_server()` returns for a plot with a title."""
    return {"alpha": 0.4, "size": 2, "title": "Movie Scores"}


@pytest.fixture
def movies() -> pd.DataFrame:
    """The movies data shipped with pyap (a copy, so a test can change it)."""
    return load_movies().copy()


@pytest.fixture
def movies_sample() -> pd.DataFrame:
    """27 real movies from `tests/data/movies_sample.csv` (5 per MPAA rating).

    The file is made by `tests/data/make_movies_sample.py`.
    """
    return pd.read_csv(DATA / "movies_sample.csv")


@pytest.fixture
def movies_small() -> pd.DataFrame:
    """Four movies, three ratings: small enough to check by eye."""
    return pd.DataFrame(
        {
            "critics_score": [10, 50, 90, 70],
            "audience_score": [20, 60, 80, 65],
            "mpaa_rating": ["G", "PG", "R", "PG"],
        }
    )


@pytest.fixture
def scatter_args(movies_small: pd.DataFrame) -> dict:
    """Arguments for `scatter_plot()`: the app's x, y, and color variables.

    A test changes one argument with ``{**scatter_args, "title": "Hi"}``.
    """
    return {
        "df": movies_small,
        "x_var": "critics_score",
        "y_var": "audience_score",
        "col_var": "mpaa_rating",
        "alpha_var": 0.5,
        "size_var": 2,
    }
