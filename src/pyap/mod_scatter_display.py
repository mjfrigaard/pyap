"""Output module: the scatter plot of the movies data."""

import logging

from shiny import module, render, ui
from shiny.types import SafeException

from .utils import scatter_plot

logger = logging.getLogger(__name__)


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

    Raises
    ------
    shiny.types.SafeException
        From the `scatterplot` output when the plot cannot be drawn (a
        missing key or a bad value). The error and its traceback are
        logged, and the user sees a short message.
    """

    logger.debug("scatter_display_server started (session %s)", session.id)

    @render.plot
    def scatterplot():
        logger.debug("Preparing scatterplot (session %s)", session.id)
        try:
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
        except (KeyError, ValueError) as e:
            logger.exception("Failed to render scatterplot (session %s)", session.id)
            raise SafeException(
                "The scatter plot could not be drawn. See the log for details."
            ) from e
