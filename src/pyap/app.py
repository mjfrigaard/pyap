# Run with: uv run pyap
"""Shiny app for exploring the movies data.

Defines the UI (`app_ui()`), the server function (`app_server()`), the
`create_app()` factory, the `app` object that `shiny run` looks for, and
the `run()` launcher. The sidebar inputs come from `pyap.mod_var_input`
(variables) and `pyap.mod_aes_input` (aesthetics), and the plot from
`pyap.mod_scatter_display`. The data come from `pyap.datasets.load_movies()`.
The CSS and logo are in the package's `www/` folder: the stylesheet is
added with `ui.include_css()` and the folder is served at `/www` with
`static_assets`.

Logging: each module logs through its own logger, and importing this
module configures nothing. `run()` (the ``pyap`` command) calls
`configure_logging()`, and so does the root ``app.py`` used for
deployment. ``shiny run pyap.app:app`` does not, so it shows no `pyap`
log lines; launch with ``uv run pyap`` to see them (see `pyap.logs` for
the ``PYAP_LOG_LEVEL`` and ``PYAP_LOG_FILE`` settings).

The app is launched as a module (`pyap.app:app`), not by file path, so
the modules in this package import each other with relative imports.
"""

import logging
from pathlib import Path

import shiny
from shiny import App, Inputs, Outputs, Session, ui

from .datasets import load_movies
from .logs import configure_logging
from .mod_aes_input import aes_input_server, aes_input_ui
from .mod_scatter_display import scatter_display_server, scatter_display_ui
from .mod_var_input import var_input_server, var_input_ui

logger = logging.getLogger(__name__)

WWW = Path(__file__).parent / "www"
"""Folder of static resources (CSS and images) shipped with the package."""


def app_ui() -> ui.Tag:
    """Build the UI for the movies app.

    Returns
    -------
    shiny.ui.Tag
        A sidebar page holding the logo, the inputs from `var_input_ui()`
        and `aes_input_ui()`, a note on the data source, and the plot from
        `scatter_display_ui()`.
    """
    movies = load_movies()
    return ui.page_sidebar(
        ui.sidebar(
            ui.img(
                src="www/shiny.png",
                alt="Shiny logo",
                height=60,
                class_="pyap-logo",
            ),
            var_input_ui("vars"),
            aes_input_ui("aes"),
        ),
        ui.include_css(WWW / "style.css"),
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


def app_server(input: Inputs, output: Outputs, session: Session) -> None:
    """Server logic for the movies app.

    Calls the server function of each module with the same id used in
    `app_ui()`, and passes the reactives returned by `var_input_server()`
    and `aes_input_server()` to `scatter_display_server()`. The start and
    end of each session are logged with the session id.

    Parameters
    ----------
    input : shiny.Inputs
        Inputs for the app (each module reads its own).
    output : shiny.Outputs
        Outputs for the app (each module renders its own).
    session : shiny.Session
        The current user session.
    """
    logger.info("Session %s started", session.id)
    session.on_ended(lambda: logger.info("Session %s ended", session.id))

    try:
        selected_vars = var_input_server("vars")
        selected_aes = aes_input_server("aes")
        scatter_display_server(
            "plot",
            df=load_movies(),
            var_inputs=selected_vars,
            aes_inputs=selected_aes,
        )
    except Exception:
        logger.exception("Could not start the modules (session %s)", session.id)
        raise
    logger.debug("app_server finished (session %s)", session.id)


def create_app() -> App:
    """Create the movies app.

    Returns
    -------
    shiny.App
        The app built from `app_ui()` and `app_server()`, with the
        package's `www/` folder served at `/www`.

    Notes
    -----
    Call tree, from ``call_tree_dir("src/pyap", root="create_app")``
    (callgrove)::

        █─create_app
        ├─█─app_ui
        │ ├─load_movies
        │ ├─var_input_ui
        │ ├─aes_input_ui
        │ └─scatter_display_ui
        └─█─app_server
          ├─█─var_input_server
          │ ├─var_input_server._log_vars
          │ └─var_input_server.selected
          ├─█─aes_input_server
          │ ├─aes_input_server._check_aes
          │ ├─aes_input_server.plot_title
          │ └─aes_input_server.selected
          ├─█─scatter_display_server
          │ └─█─scatter_display_server.scatterplot
          │   └─scatter_plot
          └─load_movies

    Examples
    --------
    >>> from pyap.app import create_app
    >>> type(create_app()).__name__
    'App'
    """
    logger.info("Creating the movies app")
    return App(app_ui(), app_server, static_assets={"/www": WWW})


app = create_app()


def run(
    host: str = "127.0.0.1",
    port: int = 8000,
    reload: bool = False,
    launch_browser: bool = True,
) -> None:
    """Launch the movies app.

    Starts a Shiny server with `shiny.run_app()`. The app is passed as the
    import string ``"pyap.app:app"`` (not the `App` object), which is what
    lets ``reload=True`` restart the app when the code changes. This is
    also the function behind the ``pyap`` console command. It is the
    entry point that sets up logging (`pyap.logs.configure_logging()`).

    Parameters
    ----------
    host : str, optional
        Host address to listen on. The default is ``"127.0.0.1"``.
    port : int, optional
        Port to listen on. The default is ``8000``; use ``0`` to pick a
        random free port.
    reload : bool, optional
        Restart the app when the source files change.
    launch_browser : bool, optional
        Open the app in a browser once the server starts.

    Examples
    --------
    Starting a server blocks the console, so this example is not a
    doctest::

        from pyap import run

        run(port=8080)
    """
    configure_logging()
    logger.info("Launching pyap at http://%s:%s", host, port)
    shiny.run_app(
        "pyap.app:app",
        host=host,
        port=port,
        reload=reload,
        launch_browser=launch_browser,
    )
