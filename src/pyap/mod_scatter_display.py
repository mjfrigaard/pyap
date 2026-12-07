"""Output module: the scatter plot of the movies data."""

from shiny import module, render, ui

from .utils import scatter_plot


@module.ui
def scatter_display_ui():
    """Scatter plot output and data source note.

    Returns
    -------
    shiny.ui.TagList
        The plot output (`scatterplot`) and a link to the course the app
        comes from.
    """
    return ui.TagList(
        ui.output_plot("scatterplot"),
        ui.hr(),
        ui.p(
            ui.em(
                "The code for this Shiny application comes from ",
                ui.a(
                    "Building Web Applications with Shiny",
                    href="https://rstudio-education.github.io/shiny-course/",
                ),
            )
        ),
    )


@module.server
def scatter_display_server(input, output, session, df, var_inputs, aes_inputs):
    """Render the scatter plot from the selected inputs.

    Parameters
    ----------
    input : shiny.Inputs
        Unused; this module has no inputs.
    output : shiny.Outputs
        Outputs rendered by the module (`scatterplot`).
    session : shiny.Session
        The current user session.
    df : pandas.DataFrame
        The movies data.
    var_inputs : shiny.reactive.Calc
        The reactive returned by `var_input_server()` (keys `x`, `y`,
        and `z`).
    aes_inputs : shiny.reactive.Calc
        The reactive returned by `aes_input_server()` (keys `alpha`,
        `size`, and `title`).
    """

    @render.plot
    def scatterplot():
        var_vals = var_inputs()
        aes_vals = aes_inputs()
        return scatter_plot(
            df=df,
            x_var=var_vals["x"],
            y_var=var_vals["y"],
            col_var=var_vals["z"],
            alpha_var=aes_vals["alpha"],
            size_var=aes_vals["size"],
            title=aes_vals["title"],
        )
