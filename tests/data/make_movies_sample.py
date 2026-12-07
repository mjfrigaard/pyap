"""Make `tests/data/movies_sample.csv`, a small sample of the movies data.

Run it from the project root when the sample needs to change::

    uv run python tests/data/make_movies_sample.py

The sample keeps the columns the app can plot and the first five movies (by
title) for each MPAA rating, so every rating, genre, and title type that the
tests rely on is present. Nothing is random, so running the script again
gives the same file.
"""

from pathlib import Path

from pyap.datasets import load_movies

COLUMNS = [
    "title",
    "title_type",
    "genre",
    "runtime",
    "mpaa_rating",
    "imdb_rating",
    "imdb_num_votes",
    "critics_rating",
    "critics_score",
    "audience_rating",
    "audience_score",
]


def make_movies_sample(per_rating: int = 5):
    """Return `per_rating` movies for each MPAA rating, with `COLUMNS` only."""
    movies = load_movies()[COLUMNS].sort_values("title")
    sample = movies.groupby("mpaa_rating").head(per_rating)
    return sample.sort_values(["mpaa_rating", "title"]).reset_index(drop=True)


if __name__ == "__main__":
    path = Path(__file__).parent / "movies_sample.csv"
    movies_sample = make_movies_sample()
    movies_sample.to_csv(path, index=False)

    # quick checks, as in the R make script
    print(
        f"wrote {len(movies_sample)} rows and {movies_sample.shape[1]} columns to {path}"
    )
    print(movies_sample["mpaa_rating"].value_counts().sort_index().to_string())
    titles = set(load_movies()["title"])
    print("all titles come from load_movies():", set(movies_sample["title"]) <= titles)
