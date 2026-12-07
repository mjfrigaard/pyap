"""Deployment entry point."""

from pyap.logs import configure_logging

configure_logging()

from pyap.app import app  # noqa: E402, F401
