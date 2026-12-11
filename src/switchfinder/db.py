"""Database connection helpers. The schema itself lives in migrations/ as plain SQL."""

from collections.abc import Iterator
from contextlib import contextmanager

import psycopg

from switchfinder.config import get_settings


def _conninfo() -> str:
    # dbmate wants ?sslmode=disable in the URL; libpq accepts it too.
    return get_settings().database_url


@contextmanager
def connect() -> Iterator[psycopg.Connection]:
    with psycopg.connect(_conninfo()) as conn:
        yield conn


def ping() -> bool:
    """Return True if Postgres answers. Used by the /healthz route."""
    try:
        with connect() as conn:
            conn.execute("SELECT 1")
        return True
    except psycopg.OperationalError:
        return False
