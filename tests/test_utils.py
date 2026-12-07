"""Unit tests for `pyap.utils.scatter_plot()`."""

import logging

import pytest
from matplotlib.figure import Figure

from pyap.utils import scatter_plot


@pytest.mark.spec("S2")
def test_scatter_plot_returns_figure(scatter_args):
    assert isinstance(scatter_plot(**scatter_args), Figure)


@pytest.mark.spec("S2")
def test_scatter_plot_labels_axes_from_column_names(scatter_args):
    ax = scatter_plot(**scatter_args).axes[0]
    assert ax.get_xlabel() == "Critics Score"
    assert ax.get_ylabel() == "Audience Score"


@pytest.mark.spec("S2")
def test_scatter_plot_draws_one_layer_per_category(scatter_args):
    ax = scatter_plot(**scatter_args).axes[0]
    assert len(ax.collections) == 3
    labels = [text.get_text() for text in ax.get_legend().get_texts()]
    assert labels == ["G", "PG", "R"]
    assert ax.get_legend().get_title().get_text() == "Mpaa Rating"


@pytest.mark.spec("S2")
def test_scatter_plot_initial_inputs_on_movies(movies):
    """Scenario: the app's initial x, y, and color values on the movies data."""
    fig = scatter_plot(movies, "critics_score", "audience_score", "mpaa_rating", 0.4, 2)
    ax = fig.axes[0]
    assert ax.get_xlabel() == "Critics Score"
    assert ax.get_ylabel() == "Audience Score"
    labels = [text.get_text() for text in ax.get_legend().get_texts()]
    assert labels == ["G", "NC-17", "PG", "PG-13", "R", "Unrated"]


@pytest.mark.spec("S2")
@pytest.mark.parametrize(
    "col_var",
    ["title_type", "genre", "mpaa_rating", "critics_rating", "audience_rating"],
)
def test_scatter_plot_colors_by_every_app_variable(movies_sample, col_var):
    """Scenario: each variable in the app's `Color by` dropdown can color the plot."""
    fig = scatter_plot(
        movies_sample, "critics_score", "audience_score", col_var, 0.5, 2
    )
    legend = fig.axes[0].get_legend()
    assert len(legend.get_texts()) == movies_sample[col_var].nunique()


@pytest.mark.spec("S2")
@pytest.mark.parametrize(
    "var",
    ["imdb_rating", "imdb_num_votes", "critics_score", "audience_score", "runtime"],
)
def test_scatter_plot_plots_every_app_variable(movies_sample, var):
    """Scenario: each variable in the x and y dropdowns can be plotted."""
    fig = scatter_plot(movies_sample, var, var, "mpaa_rating", 0.5, 2)
    ax = fig.axes[0]
    assert ax.get_xlabel() == var.replace("_", " ").title()
    assert len(ax.collections) == 6


@pytest.mark.spec("S3")
def test_scatter_plot_sets_alpha_and_size(scatter_args):
    fig = scatter_plot(**{**scatter_args, "alpha_var": 0.3, "size_var": 4})
    layer = fig.axes[0].collections[0]
    assert layer.get_alpha() == 0.3
    assert layer.get_sizes()[0] == 4**2 * 10


@pytest.mark.spec("S3")
def test_scatter_plot_title_is_optional(scatter_args):
    assert scatter_plot(**scatter_args).axes[0].get_title() == ""

    fig = scatter_plot(**{**scatter_args, "title": "Movie scores"})
    assert fig.axes[0].get_title() == "Movie scores"


@pytest.mark.parametrize("arg", ["x_var", "y_var", "col_var"])
def test_scatter_plot_missing_column_raises_key_error(scatter_args, arg):
    with pytest.raises(KeyError, match="nope"):
        scatter_plot(**{**scatter_args, arg: "nope"})


def test_scatter_plot_logs_its_arguments(scatter_args, pyap_log):
    scatter_plot(**scatter_args)

    assert pyap_log.tuples == [
        (
            "pyap.utils",
            logging.DEBUG,
            (
                "scatter_plot: x=critics_score, y=audience_score, "
                "color=mpaa_rating, alpha=0.5, size=2"
            ),
        )
    ]
    # the log call passes %s arguments, they are not formatted ahead of time
    assert pyap_log.records[0].args == (
        "critics_score",
        "audience_score",
        "mpaa_rating",
        0.5,
        2,
    )
