"""Unit tests for `pyap.utils.scatter_plot()`."""

import matplotlib
import matplotlib.pyplot as plt
import pandas as pd
import pytest
from matplotlib.figure import Figure

from pyap.utils import scatter_plot

matplotlib.use("Agg")  # draw to memory: no window, works on a server

MOVIES = pd.DataFrame(
    {
        "critics_score": [10, 50, 90, 70],
        "audience_score": [20, 60, 80, 65],
        "mpaa_rating": ["G", "PG", "R", "PG"],
    }
)


def draw(**kwargs):
    """Call `scatter_plot()` with the small data frame above."""
    args = {
        "df": MOVIES,
        "x_var": "critics_score",
        "y_var": "audience_score",
        "col_var": "mpaa_rating",
        "alpha_var": 0.5,
        "size_var": 2,
    }
    return scatter_plot(**{**args, **kwargs})


@pytest.mark.spec("S2")
def test_scatter_plot_returns_figure():
    fig = draw()
    assert isinstance(fig, Figure)
    plt.close(fig)


@pytest.mark.spec("S2")
def test_scatter_plot_labels_axes_from_column_names():
    fig = draw()
    ax = fig.axes[0]
    assert ax.get_xlabel() == "Critics Score"
    assert ax.get_ylabel() == "Audience Score"
    plt.close(fig)


@pytest.mark.spec("S2")
def test_scatter_plot_draws_one_layer_per_category():
    fig = draw()
    ax = fig.axes[0]
    assert len(ax.collections) == 3
    labels = [text.get_text() for text in ax.get_legend().get_texts()]
    assert labels == ["G", "PG", "R"]
    assert ax.get_legend().get_title().get_text() == "Mpaa Rating"
    plt.close(fig)


@pytest.mark.spec("S3")
def test_scatter_plot_sets_alpha_and_size():
    fig = draw(alpha_var=0.3, size_var=4)
    layer = fig.axes[0].collections[0]
    assert layer.get_alpha() == 0.3
    assert layer.get_sizes()[0] == 4**2 * 10
    plt.close(fig)


@pytest.mark.spec("S3")
def test_scatter_plot_title_is_optional():
    fig = draw()
    assert fig.axes[0].get_title() == ""
    plt.close(fig)

    fig = draw(title="Movie scores")
    assert fig.axes[0].get_title() == "Movie scores"
    plt.close(fig)


@pytest.mark.parametrize("arg", ["x_var", "y_var", "col_var"])
def test_scatter_plot_missing_column_raises_key_error(arg):
    with pytest.raises(KeyError, match="nope"):
        draw(**{arg: "nope"})
