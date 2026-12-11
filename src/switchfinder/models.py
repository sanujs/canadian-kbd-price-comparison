"""Database models (SQLAlchemy 2.0 typed style). The schema is Sanuj's to design.

After changing models:
    uv run alembic revision --autogenerate -m "create switches"
    uv run alembic upgrade head
Then read the generated file in migrations/versions/ before committing: autogenerate misses
some things (renames, server defaults, CHECK constraints).

Every model must be importable from this module (or imported here) so Alembic sees it.
"""

from sqlalchemy import MetaData
from sqlalchemy.orm import DeclarativeBase

# Predictable constraint names, so autogenerate can drop/alter them later.
NAMING_CONVENTION = {
    "ix": "ix_%(column_0_label)s",
    "uq": "uq_%(table_name)s_%(column_0_name)s",
    "ck": "ck_%(table_name)s_%(constraint_name)s",
    "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
    "pk": "pk_%(table_name)s",
}


class Base(DeclarativeBase):
    metadata = MetaData(naming_convention=NAMING_CONVENTION)


# TODO(sanuj): define the models. From Phase 0, the schema needs to cover:
#   - stores
#   - canonical switches (what a user searches for)
#   - store listings, linked to a canonical switch once matched
#   - price/stock observations over time, in CAD, with pack size
#   - fetch runs (when, which store, how many products, errors)
#
# Shape reminder (delete once you have real models):
#
#   class Store(Base):
#       __tablename__ = "store"
#       id: Mapped[int] = mapped_column(primary_key=True)
#       slug: Mapped[str] = mapped_column(String(64), unique=True)
#
# Money: use Numeric(10, 2) mapped to Decimal, never Float.
