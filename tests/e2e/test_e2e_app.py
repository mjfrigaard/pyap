"""End-to-end tests: the app runs in a subprocess and Playwright drives it.

Run them on their own, with a browser installed once per machine::

    uv run playwright install chromium
    uv run pytest -m e2e

`create_app_fixture()` starts the root `app.py` with `SHINY_TESTMODE=1`, which
lets `AppTestValues` read the app's inputs and the values the modules export.
"""

import re

import pytest
from playwright.sync_api import Page, expect
from shiny.playwright import controller
from shiny.pytest import create_app_fixture
from shiny.run import ShinyAppProc

pytestmark = pytest.mark.e2e

# the variable name must match the `app` argument of the tests
app = create_app_fixture("../../app.py")

PNG = re.compile(r"^data:image/png;base64,")


def test_app_process_is_running(app: ShinyAppProc) -> None:
    assert app.proc.poll() is None


@pytest.mark.spec("S2")
def test_initial_inputs_and_plot(page: Page, app: ShinyAppProc) -> None:
    """Scenario: the app starts with critics score, audience score, and rating."""
    page.goto(app.url)

    controller.InputSelect(page, "vars-x").expect_selected("critics_score")
    controller.InputSelect(page, "vars-y").expect_selected("audience_score")
    controller.InputSelect(page, "vars-z").expect_selected("mpaa_rating")
    controller.OutputPlot(page, "plot-scatterplot").expect_img_src(PNG)
    expect(page.locator(".shiny-output-error")).to_have_count(0)


@pytest.mark.spec("S2")
def test_change_dropdowns(page: Page, app: ShinyAppProc) -> None:
    """Scenario: choose variables for the x-axis, y-axis, and color."""
    page.goto(app.url)

    controller.InputSelect(page, "vars-y").set("imdb_num_votes")
    controller.InputSelect(page, "vars-x").set("runtime")
    controller.InputSelect(page, "vars-z").set("genre")

    values = controller.AppTestValues(page)
    values.expect_exports({"plot-x": "runtime", "plot-y": "imdb_num_votes"})
    values.expect_export("plot-z", "genre")
    controller.OutputPlot(page, "plot-scatterplot").expect_img_src(PNG)
    expect(page.locator(".shiny-output-error")).to_have_count(0)


@pytest.mark.spec("S3")
def test_change_aesthetics(page: Page, app: ShinyAppProc) -> None:
    """Scenario: set the alpha, size, and title, then update the title."""
    page.goto(app.url)

    controller.InputSlider(page, "aes-alpha").set("0.5")
    controller.InputSlider(page, "aes-size").set("3")
    controller.InputText(page, "aes-x").set("movie scores")
    controller.InputActionButton(page, "aes-update_plot_title").click()

    values = controller.AppTestValues(page)
    values.expect_export("plot-alpha", 0.5)
    values.expect_export("plot-size", 3)
    values.expect_export("plot-title", "Movie Scores")
    controller.OutputPlot(page, "plot-scatterplot").expect_img_src(PNG)
    expect(page.locator(".shiny-output-error")).to_have_count(0)
