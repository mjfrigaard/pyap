"""Prepare the movies dataset shipped in src/pyap/data/.

Checks the raw file for the expected shape and columns, then writes it to
the package. Run from the project root with
``uv run python data-raw/movies.py``.
"""

import shutil
from pathlib import Path

import pandas as pd

RAW = Path("data-raw/movies_raw.csv")
OUT = Path("src/pyap/data/movies.csv")

EXPECTED_ROWS = 651
EXPECTED_COLUMNS = 34
REQUIRED = [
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

movies = pd.read_csv(RAW)

missing = [col for col in REQUIRED if col not in movies.columns]
if missing:
    raise ValueError(f"columns missing from {RAW}: {missing}")
if movies.shape != (EXPECTED_ROWS, EXPECTED_COLUMNS):
    expected = (EXPECTED_ROWS, EXPECTED_COLUMNS)
    raise ValueError(f"expected shape {expected}, got {movies.shape}")

# The raw file is already tidy, so copy it byte for byte (rewriting it
# with pandas changes how some numbers are formatted).
OUT.parent.mkdir(parents=True, exist_ok=True)
shutil.copyfile(RAW, OUT)
print(f"wrote {OUT} ({movies.shape[0]} rows, {movies.shape[1]} columns)")
