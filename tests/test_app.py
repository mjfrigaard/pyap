"""Smoke tests for `create_app()`: the modules wired together as the app runs."""

import pytest
from shiny import App
from shiny.testserver import test_server

from pyap.app import create_app

INPUTS = {
    "vars-x": "critics_score",
    "vars-y": "audience_score",
    "vars-z": "mpaa_rating",
    "aes-alpha": 0.5,
    "aes-size": 3,
    "aes-x": "movie scores",
    "aes-update_plot_title": 1,
}


def test_create_app_returns_an_app():
    assert isinstance(create_app(), App)


@pytest.mark.spec("S2")
def test_app_renders_the_plot_from_the_inputs():
    with test_server(create_app()) as ts:
        ts.set_inputs(**INPUTS)

        assert ts.is_ok
        assert ts.get_output("plot-scatterplot").status == "ok"


def test_app_plot_is_silent_until_the_inputs_are_set():
    with test_server(create_app()) as ts:
        assert ts.get_output("plot-scatterplot").status == "silent"


def test_app_logs_the_start_and_end_of_a_session(pyap_log):
    with test_server(create_app()):
        pass

    messages = [r.getMessage() for r in pyap_log.records if r.name == "pyap.app"]
    assert any(m.startswith("Session ") and m.endswith(" started") for m in messages)
    assert any(m.startswith("Session ") and m.endswith(" ended") for m in messages)
