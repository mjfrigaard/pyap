"""Input module: the aesthetics (alpha, size, and title) for the scatter plot."""

import logging

from shiny import module, reactive, ui

logger = logging.getLogger(__name__)


@module.ui
def aes_input_ui():
    """Sidebar inputs for the plot aesthetics.

    Returns
    -------
    shiny.ui.TagList
        Sliders for alpha and size, a text box for the plot title, and the
        button that updates the title.
    """
    return ui.TagList(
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
        Unused; this module has no outputs.
    session : shiny.Session
        The current user session.

    Returns
    -------
    shiny.reactive.Calc
        A reactive calculation that returns a dict with the keys `alpha`,
        `size`, and `title`. The title only changes when the
        `update_plot_title` button is clicked.
    """

    logger.debug("aes_input_server started (session %s)", session.id)

    # the sliders limit the range, but log any value that gets past them
    @reactive.effect
    @reactive.event(input.alpha, input.size, ignore_init=False)
    def _check_aes():
        alpha, size = input.alpha(), input.size()
        if not 0 <= alpha <= 1:
            logger.warning("alpha=%s is not in 0 to 1 (session %s)", alpha, session.id)
        elif size <= 0:
            logger.error("size=%s must be positive (session %s)", size, session.id)
        else:
            logger.debug(
                "Aesthetics: alpha=%s, size=%s (session %s)", alpha, size, session.id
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
