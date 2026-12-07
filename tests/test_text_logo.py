"""Snapshot tests for `pyap.utils.text_logo()`.

The first run of a snapshot test writes `tests/__snapshots__/test_text_logo.ambr`.
Later runs compare the output to that file. Review a change with
`uv run pytest`, and accept it with `uv run pytest --snapshot-update`.
"""

import pytest

from pyap.utils import text_logo


def test_text_logo_default_size(snapshot):
    """Scenario: the user does not give a size, so the logo is an h3."""
    assert text_logo() == snapshot


def test_text_logo_h1(snapshot):
    """Scenario: the user wants an h1 logo."""
    assert text_logo("h1") == snapshot


def test_text_logo_invalid_size():
    """Scenario: the size is not a heading tag, so the user gets an error."""
    with pytest.raises(ValueError, match="not 'massive'"):
        text_logo("massive")
