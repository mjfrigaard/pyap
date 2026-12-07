"""Utilities for the pyap movies app: a scatter plot and a text logo.

The functions in this module are plain matplotlib and string code with no
Shiny dependencies, so they can be called from the app, from a test, or
from the Python console.
"""

import logging

import matplotlib.pyplot as plt
import pandas as pd

logger = logging.getLogger(__name__)


def scatter_plot(df, x_var, y_var, col_var, alpha_var, size_var, title=""):
    """Create a scatter plot colored by a categorical variable.

    Draws one scatter layer per category in `col_var`, so each category
    gets its own color and legend entry. Axis labels and the legend title
    are built from the column names (underscores become spaces, and each
    word is capitalized).

    Parameters
    ----------
    df : pandas.DataFrame
        Data containing the columns named in `x_var`, `y_var`, and
        `col_var`.
    x_var : str
        Name of the numeric column mapped to the x axis.
    y_var : str
        Name of the numeric column mapped to the y axis.
    col_var : str
        Name of the categorical column used to color the points. Rows
        with a missing value in this column are not plotted.
    alpha_var : float
        Point transparency, from 0 (transparent) to 1 (opaque).
    size_var : float
        Point size. The marker area is `size_var ** 2 * 10`.
    title : str, optional
        Plot title. The default (an empty string) leaves the plot
        untitled.

    Returns
    -------
    matplotlib.figure.Figure
        The figure holding the scatter plot.

    Notes
    -----
    Colors come from the matplotlib `tab10` colormap, which repeats
    after ten categories.

    Examples
    --------
    >>> from pyap.datasets import load_movies
    >>> from pyap.utils import scatter_plot
    >>> movies = load_movies()
    >>> fig = scatter_plot(movies, "critics_score", "audience_score",
    ...                    "mpaa_rating", 0.4, 3)
    """
    logger.debug(
        "scatter_plot: x=%s, y=%s, color=%s, alpha=%s, size=%s",
        x_var,
        y_var,
        col_var,
        alpha_var,
        size_var,
    )
    fig, ax = plt.subplots()

    categories = sorted(df[col_var].dropna().unique())
    cmap = plt.get_cmap("tab10")

    for i, cat in enumerate(categories):
        subset = df[df[col_var] == cat]
        ax.scatter(
            subset[x_var],
            subset[y_var],
            alpha=alpha_var,
            s=size_var ** 2 * 10,
            color=cmap(i % 10),
            label=str(cat),
        )

    ax.set_xlabel(x_var.replace("_", " ").title())
    ax.set_ylabel(y_var.replace("_", " ").title())
    if title:
        ax.set_title(title)
    ax.legend(
        title=col_var.replace("_", " ").title(),
        bbox_to_anchor=(1.05, 1),
        loc="upper left",
    )
    ax.grid(alpha=0.3)
    plt.tight_layout()

    return fig


def text_logo(size: str = "h3") -> str:
    r"""Create a text logo as an HTML string.

    The logo is a face between arrows, drawn with text characters and
    wrapped in a heading tag (``h1`` to ``h6``). The function returns a
    plain string, so it has no Shiny dependency; wrap it in `shiny.ui.HTML()`
    to show it in an app.

    Parameters
    ----------
    size : str, optional
        The heading tag around the logo: ``"h1"``, ``"h2"``, ``"h3"``,
        ``"h4"``, ``"h5"``, or ``"h6"``. The default is ``"h3"``.

    Returns
    -------
    str
        The HTML for the logo (one tag per line, ending in a newline).

    Raises
    ------
    ValueError
        If `size` is not one of ``"h1"`` to ``"h6"``.

    Examples
    --------
    >>> from pyap.utils import text_logo
    >>> print(text_logo())
    <span>
      <h3>
        <code>√\/--‹(•_•)›--√\/</code>
      </h3>
    </span>
    <BLANKLINE>
    >>> print(text_logo("h1"))
    <span>
      <h1>
        <code>√\/--‹(•_•)›--√\/</code>
      </h1>
    </span>
    <BLANKLINE>
    >>> text_logo("massive")
    Traceback (most recent call last):
        ...
    ValueError: size must be one of h1, h2, h3, h4, h5, or h6, not 'massive'
    """
    sizes = ("h1", "h2", "h3", "h4", "h5", "h6")
    if size not in sizes:
        raise ValueError(
            f"size must be one of {', '.join(sizes[:-1])}, or {sizes[-1]}, not {size!r}"
        )
    return (
        "<span>\n"
        f"  <{size}>\n"
        "    <code>√\\/--‹(•_•)›--√\\/</code>\n"
        f"  </{size}>\n"
        "</span>\n"
    )
