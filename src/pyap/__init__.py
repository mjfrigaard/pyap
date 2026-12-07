"""A Shiny for Python app-package.

`pyap` packages the movies review app as an installable Python package.
The app (UI, server, and the `app` object) lives in `pyap.app`, the
Shiny modules live in `pyap.mod_var_input` and `pyap.mod_scatter_display`,
and the plotting code they call lives in `pyap.utils`.

The public API is the names in `__all__`: `scatter_plot()` can be
called as `pyap.scatter_plot()` after `import pyap`.
"""

from pyap.utils import scatter_plot

__all__ = ["scatter_plot"]
