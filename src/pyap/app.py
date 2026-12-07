# Run with: uv run shiny run src/pyap/app.py
"""Shiny app for exploring the movies data.

Defines the UI (`app_ui`), the server function (`server()`), and the
`app` object that `shiny run` looks for. The sidebar inputs come from
`pyap.mod_var_input` and the plot from `pyap.mod_scatter_display`. The
data come from `pyap.datasets.load_movies()`, which reads the
`movies.csv` file shipped inside the package, so this module can be
imported from any working directory.
"""

from shiny import App, ui

from pyap.datasets import load_movies
from pyap.mod_var_input import var_input_ui, var_input_server
from pyap.mod_scatter_display import scatter_display_ui, scatter_display_server

movies = load_movies()

app_ui = ui.page_sidebar(
    ui.sidebar(var_input_ui("vars")),
    ui.p(
        "These data were obtained from ",
        ui.a("IMDB", href="http://www.imdb.com/"),
        " and ",
        ui.a("Rotten Tomatoes", href="https://www.rottentomatoes.com/"),
        ".",
    ),
    ui.p(
        f"The data represent {len(movies)} randomly sampled movies "
        "released between 1972 to 2014 in the United States."
    ),
    scatter_display_ui("plot"),
)


def server(input, output, session):
    """Server logic for the movies app.

    Calls the server function of each module with the same id used in
    `app_ui`, and passes the selected inputs from `var_input_server()`
    to `scatter_display_server()`.

    Parameters
    ----------
    input : shiny.Inputs
        Inputs for the app (each module reads its own).
    output : shiny.Outputs
        Outputs for the app (each module renders its own).
    session : shiny.Session
        The current user session.
    """
    selected_vars = var_input_server("vars")
    scatter_display_server("plot", df=movies, var_inputs=selected_vars)


app = App(app_ui, server)
