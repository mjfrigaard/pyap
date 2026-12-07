"""A Shiny for Python app-package.

`pyap` packages the movies review app as an installable Python package.
The app (UI, server, and the `app` object) lives in `pyap.app`, the
Shiny modules live in `pyap.mod_var_input`, `pyap.mod_aes_input`, and
`pyap.mod_scatter_display`, the plotting code they call lives in
`pyap.utils`, and the movies data are loaded by `pyap.datasets`.

The public API is the names in `__all__`: `scatter_plot()`,
`load_movies()`, and `run()` can be called as `pyap.scatter_plot()`,
`pyap.load_movies()`, and `pyap.run()` after `import pyap`. Run `pyap`
in a terminal (or `pyap.run()` in Python) to launch the app.
"""

from .app import run
from .datasets import load_movies
from .utils import scatter_plot

__all__ = ["load_movies", "run", "scatter_plot"]
