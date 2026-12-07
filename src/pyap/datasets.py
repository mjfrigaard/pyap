"""Datasets shipped with pyap."""

import logging
from functools import cache
from importlib.resources import files

import pandas as pd

__all__ = ["load_movies"]

logger = logging.getLogger(__name__)


@cache
def load_movies() -> pd.DataFrame:
    """Load the movies dataset shipped with the package.

    The file is found with `importlib.resources`, so this works from any
    working directory. The result is cached: every call returns the same
    object, so use ``.copy()`` before changing it in place.

    Returns
    -------
    pandas.DataFrame
        One row per movie (651 rows) with 34 columns:

        title : str
            Movie title.
        title_type : str
            ``Documentary``, ``Feature Film``, or ``TV Movie``.
        genre : str
            Movie genre (``Action & Adventure``, ``Animation``, ...).
        runtime : float
            Movie length in minutes.
        mpaa_rating : str
            ``G``, ``NC-17``, ``PG``, ``PG-13``, ``R``, or ``Unrated``.
        studio : str
            Name of the studio.
        thtr_rel_date : str
            Theater release date (ISO 8601 text).
        thtr_rel_year : int
            Theater release year.
        thtr_rel_month : int
            Theater release month.
        thtr_rel_day : int
            Theater release day.
        dvd_rel_date : str
            DVD release date (ISO 8601 text).
        dvd_rel_year : float
            DVD release year.
        dvd_rel_month : float
            DVD release month.
        dvd_rel_day : float
            DVD release day.
        imdb_rating : float
            Internet Movie Database rating.
        imdb_num_votes : int
            Internet Movie Database number of votes.
        critics_rating : str
            Rotten Tomatoes rating: ``Certified Fresh``, ``Fresh``, or
            ``Rotten``.
        critics_score : int
            Rotten Tomatoes critics score, 0 to 100.
        audience_rating : str
            Audience rating: ``Spilled`` or ``Upright``.
        audience_score : int
            Rotten Tomatoes audience score, 0 to 100.
        best_pic_nom : str
            Best picture nomination (``no`` or ``yes``).
        best_pic_win : str
            Best picture win (``no`` or ``yes``).
        best_actor_win : str
            Best actor win (``no`` or ``yes``).
        best_actress_win : str
            Best actress win (``no`` or ``yes``).
        best_dir_win : str
            Best director win (``no`` or ``yes``).
        top200_box : str
            In the top 200 box office (``no`` or ``yes``).
        director : str
            Name of the director.
        actor1 : str
            Name of the leading actor.
        actor2 : str
            Name of the supporting actor.
        actor3 : str
            Name of the third actor.
        actor4 : str
            Name of the fourth actor.
        actor5 : str
            Name of the fifth actor.
        imdb_url : str
            Internet Movie Database URL.
        rt_url : str
            Rotten Tomatoes URL.

    Notes
    -----
    The data come from the `Building Web Applications with Shiny
    <https://rstudio-education.github.io/shiny-course/>`_ course. The file
    in ``src/pyap/data/`` is made from ``data-raw/movies_raw.csv`` by
    ``data-raw/movies.py``.

    Examples
    --------
    >>> from pyap.datasets import load_movies
    >>> movies = load_movies()
    >>> movies.shape
    (651, 34)
    >>> list(movies.columns[:3])
    ['title', 'title_type', 'genre']
    """
    path = files("pyap") / "data" / "movies.csv"
    with path.open("rb") as f:
        movies = pd.read_csv(f)
    logger.info("Loaded %d rows from %s", len(movies), path)
    return movies
