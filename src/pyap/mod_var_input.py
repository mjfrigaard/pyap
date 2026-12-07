"""Input module: the variables (x, y, and color) for the scatter plot."""

from pprint import pformat

from shiny import module, reactive, render, ui


@module.ui
def var_input_ui():
    """Sidebar inputs for the plot variables.

    Returns
    -------
    shiny.ui.TagList
        Dropdowns for the x, y, and color variables, and the `vals` code
        output that shows this module's inputs (debugging).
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
        ui.strong(ui.code("var_input"), " module reactive ", ui.code("inputs")),
        ui.output_code("vals"),
    )


@module.server
def var_input_server(input, output, session):
    """Collect the variable inputs into one reactive value.

    Parameters
    ----------
    input : shiny.Inputs
        Inputs from `var_input_ui()` (`x`, `y`, and `z`).
    output : shiny.Outputs
        Outputs rendered by the module (`vals`, the module's inputs).
    session : shiny.Session
        The current user session.

    Returns
    -------
    shiny.reactive.Calc
        A reactive calculation that returns a dict with the keys `x`, `y`,
        and `z`.
    """

    # debugging: show this module's inputs (bare ids) in the UI
    @render.code
    def vals():
        return pformat(
            {"x": input.x(), "y": input.y(), "z": input.z()}, sort_dicts=False
        )

    @reactive.calc
    def selected():
        return {"x": input.x(), "y": input.y(), "z": input.z()}

    return selected
