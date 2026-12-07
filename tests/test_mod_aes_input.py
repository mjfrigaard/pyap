"""Tests for `aes_input_server()`, run with `shiny.testserver.test_server()`."""

import logging

import pytest
from shiny import Inputs, Outputs, Session
from shiny.testmode import export_test_values
from shiny.testserver import test_server

from pyap.mod_aes_input import aes_input_server


def wrapper_server(input: Inputs, output: Outputs, session: Session) -> None:
    """Call the module as the app does and export the reactive it returns."""
    export_test_values(returned=aes_input_server("aes"))


@pytest.fixture
def ts():
    """A new session for each test, so inputs do not leak between tests."""
    with test_server(wrapper_server) as session:
        yield session


@pytest.mark.spec("S3")
def test_aes_input_server_returns_alpha_size_and_title(ts):
    ts.make_scope("aes").set_inputs(
        alpha=0.7, size=4, x="movie scores", update_plot_title=1
    )

    assert ts.get_export("returned") == {
        "alpha": 0.7,
        "size": 4,
        "title": "Movie Scores",
    }


@pytest.mark.spec("S3")
def test_aes_input_server_title_changes_only_on_button_click(ts):
    scope = ts.make_scope("aes")
    scope.set_inputs(alpha=0.7, size=4, x="first plot", update_plot_title=1)
    assert ts.get_export("returned").value["title"] == "First Plot"

    scope.set_inputs(x="second plot")  # typing does not change the title
    assert ts.get_export("returned").value["title"] == "First Plot"

    scope.set_inputs(update_plot_title=2)  # clicking the button does
    assert ts.get_export("returned").value["title"] == "Second Plot"


def test_aes_input_server_warns_when_alpha_is_out_of_range(ts, pyap_log):
    ts.make_scope("aes").set_inputs(alpha=1.5, size=2, x="", update_plot_title=1)

    warnings = [r for r in pyap_log.records if r.levelno == logging.WARNING]
    assert len(warnings) == 1
    assert warnings[0].name == "pyap.mod_aes_input"
    assert warnings[0].getMessage().startswith("alpha=1.5 is not in 0 to 1")


def test_aes_input_server_logs_an_error_when_size_is_not_positive(ts, pyap_log):
    ts.make_scope("aes").set_inputs(alpha=0.5, size=0, x="", update_plot_title=1)

    errors = [r for r in pyap_log.records if r.levelno == logging.ERROR]
    assert len(errors) == 1
    assert errors[0].getMessage().startswith("size=0 must be positive (session ")
