"""Tests for `var_input_server()`, run with `shiny.testserver.test_server()`."""

import logging

import pytest
from shiny import Inputs, Outputs, Session
from shiny.testmode import export_test_values
from shiny.testserver import test_server

from pyap.mod_var_input import var_input_server


def wrapper_server(input: Inputs, output: Outputs, session: Session) -> None:
    """Call the module as the app does and export the reactive it returns."""
    export_test_values(returned=var_input_server("vars"))


@pytest.fixture
def ts():
    """A new session for each test, so inputs do not leak between tests."""
    with test_server(wrapper_server) as session:
        yield session


@pytest.mark.spec("S2")
def test_var_input_server_returns_the_selected_variables(ts):
    ts.make_scope("vars").set_inputs(x="runtime", y="imdb_rating", z="genre")

    assert ts.get_export("returned") == {
        "x": "runtime",
        "y": "imdb_rating",
        "z": "genre",
    }


@pytest.mark.spec("S2")
def test_var_input_server_follows_a_changed_input(ts):
    scope = ts.make_scope("vars")
    scope.set_inputs(x="runtime", y="imdb_rating", z="genre")

    scope.set_inputs(y="audience_score")

    assert ts.get_export("returned").value["y"] == "audience_score"


def test_var_input_server_logs_the_selection(ts, pyap_log):
    ts.make_scope("vars").set_inputs(x="runtime", y="imdb_rating", z="genre")

    logged = [r for r in pyap_log.records if r.name == "pyap.mod_var_input"]
    assert logged[-1].levelno == logging.DEBUG
    assert (
        logged[-1]
        .getMessage()
        .startswith("Variables: x=runtime, y=imdb_rating, z=genre (session ")
    )
