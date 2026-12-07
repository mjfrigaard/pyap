"""Tests for `scatter_display_server()`, run with `test_server()`.

The module takes two reactives from the input modules, so the tests pass
plain stand-ins (`reactive.value()` or a function) instead of running
`var_input_server()` and `aes_input_server()`.
"""

import logging

import pytest
from shiny import Inputs, Outputs, Session, reactive
from shiny.testserver import test_server

from pyap.mod_scatter_display import scatter_display_server


def make_server(movies, var_inputs, aes_inputs):
    """Make a server function that runs the module with these stand-ins."""

    def server(input: Inputs, output: Outputs, session: Session) -> None:
        scatter_display_server(
            "plot",
            df=movies,
            var_inputs=reactive.value(var_inputs),
            aes_inputs=lambda: aes_inputs,
        )

    return server


@pytest.mark.spec("S2")
def test_scatter_display_server_renders_the_plot(movies, var_inputs, aes_inputs):
    server = make_server(movies, var_inputs, aes_inputs)

    with test_server(server) as ts:
        plot = ts.make_scope("plot").get_output("scatterplot")

        assert plot.status == "ok"
        assert {"src", "width", "height"} <= set(plot.value)
        assert plot.value["src"].startswith("data:image/png;base64,")


@pytest.mark.spec("S3")
def test_scatter_display_server_exports_what_the_plot_is_built_from(
    movies, var_inputs, aes_inputs
):
    server = make_server(movies, var_inputs, aes_inputs)

    with test_server(server) as ts:
        assert ts.get_export("plot-x") == "critics_score"
        assert ts.get_export("plot-y") == "audience_score"
        assert ts.get_export("plot-z") == "mpaa_rating"
        assert ts.get_export("plot-alpha") == 0.4
        assert ts.get_export("plot-size") == 2
        assert ts.get_export("plot-title") == "Movie Scores"


def test_scatter_display_server_reports_a_bad_column(
    movies, var_inputs, aes_inputs, pyap_log
):
    server = make_server(movies, {**var_inputs, "x": "nope"}, aes_inputs)

    with test_server(server) as ts:
        plot = ts.get_output("plot-scatterplot")

        assert plot.status == "error"
        assert plot.error == (
            "The scatter plot could not be drawn. See the log for details."
        )
        assert not ts.is_ok

    (record,) = [r for r in pyap_log.records if r.levelno == logging.ERROR]
    assert record.name == "pyap.mod_scatter_display"
    assert record.exc_info[0] is KeyError
    assert "nope" in str(record.exc_info[1])


@pytest.mark.spec("S3")
def test_scatter_display_server_needs_the_aesthetics_title(
    movies, var_inputs, aes_inputs, pyap_log
):
    """The title key is `title`: reading `x` (the 12.2 bug) fails this test."""
    no_title = {k: v for k, v in aes_inputs.items() if k != "title"}
    server = make_server(movies, var_inputs, no_title)

    with test_server(server) as ts:
        assert ts.get_output("plot-scatterplot").status == "error"

    (record,) = [r for r in pyap_log.records if r.levelno == logging.ERROR]
    assert str(record.exc_info[1]) == "'title'"
