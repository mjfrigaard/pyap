# Run with: uv run shiny run src/pyap/app.py

from shiny import App, ui
import pandas as pd

from pyap.mod_var_input import var_input_ui, var_input_server
from pyap.mod_scatter_display import scatter_display_ui, scatter_display_server

movies = pd.read_csv("movies.csv")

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
    selected_vars = var_input_server("vars")
    scatter_display_server("plot", df=movies, var_inputs=selected_vars)


app = App(app_ui, server)
