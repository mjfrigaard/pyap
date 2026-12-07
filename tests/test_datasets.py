"""Tests for `pyap.datasets.load_movies()`."""

import pytest
from pandas.api.types import is_numeric_dtype, is_string_dtype

from pyap.datasets import load_movies


@pytest.mark.spec("S1")
def test_load_movies_has_continuous_review_variables():
    movies = load_movies()
    for column in ["critics_score", "audience_score", "imdb_rating"]:
        assert is_numeric_dtype(movies[column]), column


@pytest.mark.spec("S1")
def test_load_movies_has_categorical_variables():
    movies = load_movies()
    for column in ["mpaa_rating", "genre"]:
        assert is_string_dtype(movies[column]), column
    assert set(movies["mpaa_rating"]) == {"G", "NC-17", "PG", "PG-13", "R", "Unrated"}
