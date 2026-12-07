"""Tests for `pyap.logs.configure_logging()` and the package's logging setup."""

import logging

import pytest

import pyap
from pyap.logs import configure_logging

NAMES = {"pyap-console", "pyap-file"}


@pytest.fixture
def restore_logging():
    """Undo what `configure_logging()` does to the root and `pyap` loggers."""
    root = logging.getLogger()
    level = logging.getLogger("pyap").level
    yield
    for handler in list(root.handlers):
        if handler.get_name() in NAMES:
            root.removeHandler(handler)
            handler.close()
    logging.getLogger("pyap").setLevel(level)
    logging.captureWarnings(False)


def test_import_pyap_adds_only_a_null_handler():
    handlers = logging.getLogger("pyap").handlers
    assert handlers
    assert all(isinstance(h, logging.NullHandler) for h in handlers)
    assert pyap.__name__ == "pyap"


def test_configure_logging_sets_the_pyap_level(restore_logging):
    configure_logging(level="warning")
    assert logging.getLogger("pyap").level == logging.WARNING


def test_configure_logging_reads_the_level_from_the_environment(
    monkeypatch, restore_logging
):
    monkeypatch.setenv("PYAP_LOG_LEVEL", "DEBUG")
    configure_logging()
    assert logging.getLogger("pyap").level == logging.DEBUG


def test_configure_logging_rejects_an_unknown_level(restore_logging):
    with pytest.raises(ValueError, match="Unknown log level 'LOUD'"):
        configure_logging(level="loud")


def test_configure_logging_writes_records_to_the_file(tmp_path, restore_logging):
    log_file = tmp_path / "_logs" / "app.log"

    configure_logging(level="INFO", log_file=str(log_file))
    logging.getLogger("pyap.demo").info("hello from the test")

    text = log_file.read_text(encoding="utf-8")
    assert "INFO     pyap.demo: hello from the test" in text
