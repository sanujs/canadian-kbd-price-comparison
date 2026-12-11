"""Database models (SQLAlchemy 2.0 typed style). The schema is Sanuj's to design.

After changing models:
    uv run alembic revision --autogenerate -m "create switches"
    uv run alembic upgrade head
Then read the generated file in migrations/versions/ before committing: autogenerate misses
some things (renames, server defaults, CHECK constraints).

Every model must be importable from this module (or imported here) so Alembic sees it.
"""

import datetime
import enum
from decimal import Decimal

from sqlalchemy import (
    DateTime,
    ForeignKey,
    Index,
    MetaData,
    Numeric,
    String,
    Text,
    func,
)
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship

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


class ProductType(enum.Enum):
    SWITCH = "switch"
    KEYBOARD = "keyboard"
    KEYCAP = "keycap"


class Store(Base):
    __tablename__ = "stores"

    id: Mapped[int] = mapped_column(primary_key=True)
    slug: Mapped[str] = mapped_column(String(64), unique=True)
    name: Mapped[str] = mapped_column(String(64), unique=True)
    base_url: Mapped[str] = mapped_column(unique=True)


class Product(Base):
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(64), unique=True)
    type: Mapped[ProductType] = mapped_column()
    listings: Mapped[list["Listing"]] = relationship(
        back_populates="product", cascade="all, delete-orphan", lazy="selectin"
    )


class Listing(Base):
    __tablename__ = "listings"

    id: Mapped[int] = mapped_column(primary_key=True)
    price: Mapped[Decimal] = mapped_column(Numeric(10, 2))
    quantity: Mapped[int | None] = mapped_column()
    store_id: Mapped[int] = mapped_column(ForeignKey("stores.id"))
    product_id: Mapped[int | None] = mapped_column(ForeignKey("products.id"))
    product: Mapped["Product | None"] = relationship(back_populates="listings")
    currency: Mapped[str] = mapped_column(default="CAD")


class PriceHistory(Base):
    __tablename__ = "price_history"

    id: Mapped[int] = mapped_column(primary_key=True)
    price: Mapped[Decimal] = mapped_column(Numeric(10, 2))
    observed_at: Mapped[datetime.datetime] = mapped_column(DateTime(timezone=True))
    listing_id: Mapped[int] = mapped_column(ForeignKey("listings.id"))


class FetchLog(Base):
    """One row per attempt to fetch a store's catalogue, successful or not."""

    __tablename__ = "fetch_logs"
    __table_args__ = (Index("ix_fetch_logs_store_id_checked_at", "store_id", "checked_at"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    store_id: Mapped[int] = mapped_column(ForeignKey("stores.id"))
    checked_at: Mapped[datetime.datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )
    succeeded: Mapped[bool] = mapped_column()
    product_count: Mapped[int | None] = mapped_column()
    error: Mapped[str | None] = mapped_column(Text)
