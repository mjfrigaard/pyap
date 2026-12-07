"""Input module: the sidebar controls for the scatter plot."""

from pprint import pformat

from shiny import module, reactive, render, ui


@module.ui
def var_input_ui():
    """Sidebar inputs for the scatter plot.

    Returns
    -------
    shiny.ui.TagList
        Dropdowns for the x, y, and color variables, sliders for alpha
        and size, a text box for the plot title, and the button that
        updates the title. The `var_vals` code output below the dropdowns
        shows the selected x, y, and color variables (print debugging).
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
        ui.output_code("var_vals"),
        ui.input_slider("alpha", "Alpha:", min=0.0, max=1.0, value=0.4, step=0.05),
        ui.input_slider("size", "Size:", min=1, max=5, value=2),
        ui.input_text(
            "plot_title",
            "Plot title",
            placeholder="Enter text to be used as plot title",
        ),
        ui.input_action_button("update_plot_title", "Update plot title"),
    )


@module.server
def var_input_server(input, output, session):
    """Collect the sidebar inputs into one reactive value.

    Parameters
    ----------
    input : shiny.Inputs
        Inputs from `var_input_ui()` (`x`, `y`, `z`, `alpha`, `size`,
        `plot_title`, and `update_plot_title`).
    output : shiny.Outputs
        Outputs rendered by the module (`var_vals`, the selected variables).
    session : shiny.Session
        The current user session.

    Returns
    -------
    shiny.reactive.Calc
        A reactive calculation that returns a dict with the keys `x`,
        `y`, `z`, `alpha`, `size`, and `title`. The title only changes
        when the `update_plot_title` button is clicked.
    """

    # print debugging: print the selected variables to the console
    @reactive.effect
    @reactive.event(input.x, input.y, input.z, ignore_init=False)
    def _print_vars():
        print("Selected x, y, and color:")
        print({"x": input.x(), "y": input.y(), "color": input.z()})

    # print debugging: show the selected variables in the UI
    @render.code
    def var_vals():
        return pformat(
            {"x": input.x(), "y": input.y(), "color": input.z()}, sort_dicts=False
        )

    # only updates title when button is clicked, runs on init with empty string
    @reactive.calc
    @reactive.event(input.update_plot_title, ignore_none=False, ignore_init=False)
    def plot_title():
        return input.plot_title().title()

    @reactive.calc
    def selected():
        return {
            "x": input.x(),
            "y": input.y(),
            "z": input.z(),
            "alpha": input.alpha(),
            "size": input.size(),
            "title": plot_title(),
        }

    return selected
