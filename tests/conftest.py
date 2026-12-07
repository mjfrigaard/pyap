"""Shared fixtures for the pyap tests (pytest loads this file automatically)."""

import matplotlib
import matplotlib.pyplot as plt
import pandas as pd
import pytest

from pyap.datasets import load_movies

matplotlib.use("Agg")  # draw to memory: no window, works on a server


@pytest.fixture(autouse=True)
def close_figures():
    """Close every matplotlib figure after each test (no `plt.close()` calls)."""
    yield
    plt.close("all")


@pytest.fixture
def movies() -> pd.DataFrame:
    """The movies data shipped with pyap (a copy, so a test can change it)."""
    return load_movies().copy()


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
