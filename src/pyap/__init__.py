"""A Shiny for Python app-package.

`pyap` packages the movies review app as an installable Python package.
The app (UI, server, and the `app` object) lives in `pyap.app`, the
Shiny modules live in `pyap.mod_var_input` and `pyap.mod_scatter_display`,
the plotting code they call lives in `pyap.utils`, and the movies data
are loaded by `pyap.datasets`.

The public API is the names in `__all__`: `scatter_plot()` and
`load_movies()` can be called as `pyap.scatter_plot()` and
`pyap.load_movies()` after `import pyap`.
"""

from pyap.datasets import load_movies
from pyap.utils import scatter_plot

__all__ = ["load_movies", "scatter_plot"]
