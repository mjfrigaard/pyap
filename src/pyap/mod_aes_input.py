"""Input module: the aesthetics (alpha, size, and title) for the scatter plot."""

from pprint import pformat

from shiny import module, reactive, render, ui


@module.ui
def aes_input_ui():
    """Sidebar inputs for the plot aesthetics.

    Returns
    -------
    shiny.ui.TagList
        The `vals` code output that shows this module's inputs (debugging),
        sliders for alpha and size, a text box for the plot title, and the
        button that updates the title.
    """
    return ui.TagList(
        ui.strong(ui.code("aes_input"), " module reactive ", ui.code("inputs")),
        ui.output_code("vals"),
        ui.input_slider("alpha", "Alpha:", min=0.0, max=1.0, value=0.4, step=0.05),
        ui.input_slider("size", "Size:", min=1, max=5, value=2),
        ui.input_text(
            "x",
            "Plot title",
            placeholder="Enter text to be used as plot title",
        ),
        ui.input_action_button("update_plot_title", "Update plot title"),
    )


@module.server
def aes_input_server(input, output, session):
    """Collect the aesthetic inputs into one reactive value.

    Parameters
    ----------
    input : shiny.Inputs
        Inputs from `aes_input_ui()` (`alpha`, `size`, `x`, and
        `update_plot_title`). The title text box has the id `x`; inside
        this module that is `aes-x`, not the `vars-x` of the variable
        module.
    output : shiny.Outputs
        Outputs rendered by the module (`vals`, the module's inputs).
    session : shiny.Session
        The current user session.

    Returns
    -------
    shiny.reactive.Calc
        A reactive calculation that returns a dict with the keys `alpha`,
        `size`, and `title`. The title only changes when the
        `update_plot_title` button is clicked.
    """

    # debugging: show this module's inputs (bare ids) in the UI
    @render.code
    def vals():
        return pformat(
            {
                "alpha": input.alpha(),
                "size": input.size(),
                "x": input.x(),
                "update_plot_title": input.update_plot_title(),
            },
            sort_dicts=False,
        )

    # only updates title when button is clicked, runs on init with empty string
    @reactive.calc
    @reactive.event(input.update_plot_title, ignore_none=False, ignore_init=False)
    def plot_title():
        return input.x().title()

    @reactive.calc
    def selected():
        return {
            "alpha": input.alpha(),
            "size": input.size(),
            "title": plot_title(),
        }

    return selected
