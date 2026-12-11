"""SQLAlchemy engine and session setup.

Schema lives in switchfinder.models; migrations are generated from it with Alembic.
"""

from collections.abc import Iterator
from functools import lru_cache

from sqlalchemy import Engine, create_engine, text
from sqlalchemy.engine import make_url
from sqlalchemy.exc import OperationalError
from sqlalchemy.orm import Session, sessionmaker

from switchfinder.config import get_settings


def database_url() -> str:
    """DATABASE_URL, forced onto the psycopg 3 driver (postgresql:// -> postgresql+psycopg://)."""
    url = make_url(get_settings().database_url)
    if url.drivername in ("postgresql", "postgres"):
        url = url.set(drivername="postgresql+psycopg")
    return url.render_as_string(hide_password=False)


@lru_cache
def get_engine() -> Engine:
    return create_engine(database_url(), pool_pre_ping=True)


@lru_cache
def get_sessionmaker() -> sessionmaker[Session]:
    return sessionmaker(get_engine(), expire_on_commit=False)


def get_session() -> Iterator[Session]:
    """FastAPI dependency: one session per request, closed afterwards.

    Commit explicitly in write paths; reads need nothing extra.
    """
    with get_sessionmaker()() as session:
        yield session


def ping() -> bool:
    """Return True if Postgres answers. Used by the /healthz route."""
    try:
        with get_engine().connect() as conn:
            conn.execute(text("SELECT 1"))
        return True
    except OperationalError:
        return False
