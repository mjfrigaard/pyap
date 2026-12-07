"""A Shiny for Python app-package.

`pyap` packages the movies review app as an installable Python package.
The app (UI, server, and the `app` object) lives in `pyap.app`, the
Shiny modules live in `pyap.mod_var_input`, `pyap.mod_aes_input`, and
`pyap.mod_scatter_display`, the plotting code they call and the text logo
live in `pyap.utils`, and the movies data are loaded by `pyap.datasets`.

The public API is the names in `__all__`: `scatter_plot()`,
`text_logo()`, `load_movies()`, and `run()` can be called as
`pyap.scatter_plot()`, `pyap.text_logo()`, `pyap.load_movies()`, and
`pyap.run()` after `import pyap`. Run `pyap` in a terminal (or
`pyap.run()` in Python) to launch the app.

Every module logs through ``logging.getLogger(__name__)``. The package
adds only a `NullHandler`, so ``import pyap`` configures no logging.
Handlers and levels are set in one place, `pyap.logs.configure_logging()`,
which the entry points call: `pyap.run()` and the root ``app.py``.
"""

import logging

from .app import run
from .datasets import load_movies
from .utils import scatter_plot, text_logo

logging.getLogger(__name__).addHandler(logging.NullHandler())

__all__ = ["load_movies", "run", "scatter_plot", "text_logo"]
