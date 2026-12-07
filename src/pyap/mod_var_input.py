"""Input module: the variables (x, y, and color) for the scatter plot."""

import logging

from shiny import module, reactive, ui

logger = logging.getLogger(__name__)


@module.ui
def var_input_ui():
    """Sidebar inputs for the plot variables.

    Returns
    -------
    shiny.ui.TagList
        Dropdowns for the x, y, and color variables.
    """
    return ui.TagList(
        ui.input_select(
            "y",
            "Y-axis:",
            choices={
                "imdb_rating": "IMDB rating",
                "imdb_num_votes": "IMDB number of votes",
                "critics_score": "Critics Score",
                "audience_score": "Audience Score",
                "runtime": "Runtime",
            },
            selected="audience_score",
        ),
        ui.input_select(
            "x",
            "X-axis:",
            choices={
                "imdb_rating": "IMDB rating",
                "imdb_num_votes": "IMDB number of votes",
                "critics_score": "Critics Score",
                "audience_score": "Audience Score",
                "runtime": "Runtime",
            },
            selected="critics_score",
        ),
        ui.input_select(
            "z",
            "Color by:",
            choices={
                "title_type": "Title Type",
                "genre": "Genre",
                "mpaa_rating": "MPAA Rating",
                "critics_rating": "Critics Rating",
                "audience_rating": "Audience Rating",
            },
            selected="mpaa_rating",
        ),
    )


@module.server
def var_input_server(input, output, session):
    """Collect the variable inputs into one reactive value.

    Parameters
    ----------
    input : shiny.Inputs
        Inputs from `var_input_ui()` (`x`, `y`, and `z`).
    output : shiny.Outputs
        Unused; this module has no outputs.
    session : shiny.Session
        The current user session.

    Returns
    -------
    shiny.reactive.Calc
        A reactive calculation that returns a dict with the keys `x`, `y`,
        and `z`.
    """

    logger.debug("var_input_server started (session %s)", session.id)

    @reactive.effect
    @reactive.event(input.x, input.y, input.z, ignore_init=False)
    def _log_vars():
        logger.debug(
            "Variables: x=%s, y=%s, z=%s (session %s)",
            input.x(),
            input.y(),
            input.z(),
            session.id,
        )

    @reactive.calc
    def selected():
        return {"x": input.x(), "y": input.y(), "z": input.z()}

    return selected
