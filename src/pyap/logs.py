"""Logging setup for the pyap app.

The modules in `pyap` only create loggers (``logging.getLogger(__name__)``)
and emit records. This module decides where the records go and which
levels are kept. It is called only from the app's entry points: `run()`
in `pyap.app` (the ``pyap`` command) and the root ``app.py`` used for
deployment. Importing `pyap` never calls it.

Two environment variables control the setup, so development and
production differ without code changes:

``PYAP_LOG_LEVEL``
    Level for the ``pyap`` loggers: ``DEBUG``, ``INFO`` (the default),
    ``WARNING``, ``ERROR``, or ``CRITICAL``.
``PYAP_LOG_FILE``
    Path of a log file (for example ``_logs/app.log``). When it is not
    set, records go to the console only.
"""

import logging
import logging.handlers
import os
from pathlib import Path

__all__ = ["configure_logging"]


def _attach(logger: logging.Logger, handler: logging.Handler, name: str) -> None:
    """Add `handler` to `logger` unless a handler with this name is there."""
    if any(h.get_name() == name for h in logger.handlers):
        handler.close()
        return
    handler.set_name(name)
    logger.addHandler(handler)


def configure_logging(level: str | None = None, log_file: str | None = None) -> None:
    """Send the app's log records to the console and an optional file.

    The handlers are added to the root logger, so warnings from other
    libraries (shiny, pandas) reach the same console and file. The
    ``pyap`` logger only sets its own level. The function is safe to call
    more than once: a handler it already added is not added again, and
    handlers that something else added (for example pytest's) are never
    removed. A second call can change the level, but not the file.

    Parameters
    ----------
    level : str, optional
        Level for the ``pyap`` loggers. When ``None`` (the default), the
        ``PYAP_LOG_LEVEL`` environment variable is used, then ``"INFO"``.
    log_file : str, optional
        Path of a log file. When ``None`` (the default), the
        ``PYAP_LOG_FILE`` environment variable is used. The folder is
        created if it does not exist, and the file is rotated at about
        1 MB (five old files are kept).

    Raises
    ------
    ValueError
        If `level` is not a logging level name.

    Examples
    --------
    >>> import logging
    >>> from pyap.logs import configure_logging
    >>> configure_logging(level="debug")
    >>> configure_logging(level="debug")
    >>> logging.getLogger("pyap").getEffectiveLevel() == logging.DEBUG
    True
    >>> [h.get_name() for h in logging.getLogger().handlers].count("pyap-console")
    1
    >>> configure_logging(level="INFO")
    >>> logging.getLogger("pyap").getEffectiveLevel() == logging.INFO
    True
    """
    level = (level or os.environ.get("PYAP_LOG_LEVEL") or "INFO").upper()
    if level not in logging.getLevelNamesMapping():
        raise ValueError(f"Unknown log level {level!r} (try DEBUG, INFO, or WARNING)")
    log_file = log_file or os.environ.get("PYAP_LOG_FILE")

    formatter = logging.Formatter("%(asctime)s %(levelname)-8s %(name)s: %(message)s")
    root = logging.getLogger()

    console = logging.StreamHandler()
    console.setFormatter(formatter)
    _attach(root, console, "pyap-console")

    if log_file:
        Path(log_file).parent.mkdir(parents=True, exist_ok=True)
        file = logging.handlers.RotatingFileHandler(
            log_file, maxBytes=1_000_000, backupCount=5, encoding="utf-8"
        )
        file.setFormatter(formatter)
        _attach(root, file, "pyap-file")

    logging.getLogger("pyap").setLevel(level)
    logging.captureWarnings(True)
