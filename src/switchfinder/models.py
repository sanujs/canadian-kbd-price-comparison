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
from typing import Any

from sqlalchemy import (
    BigInteger,
    DateTime,
    ForeignKey,
    Index,
    MetaData,
    Numeric,
    String,
    Text,
    UniqueConstraint,
    func,
)
from sqlalchemy import (
    Enum as SQLEnum,
)
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship

# Predictable constraint names, so autogenerate can drop/alter them later.
NAMING_CONVENTION = {
    "ix": "ix_%(column_0_label)s",
    "uq": "uq_%(table_name)s_%(column_0_N_name)s",
    "ck": "ck_%(table_name)s_%(constraint_name)s",
    "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
    "pk": "pk_%(table_name)s",
}


def _enum_values(e: type[enum.Enum]) -> list[str]:
    """Store enum values ("60%") rather than member names ("SIXTY")."""
    return [m.value for m in e]


class Base(DeclarativeBase):
    metadata = MetaData(naming_convention=NAMING_CONVENTION)


## Core tables


class Store(Base):
    __tablename__ = "stores"

    id: Mapped[int] = mapped_column(primary_key=True)
    slug: Mapped[str] = mapped_column(String(64), unique=True)
    name: Mapped[str] = mapped_column(String(64), unique=True)
    base_url: Mapped[str] = mapped_column(unique=True)
    listings: Mapped[list["Listing"]] = relationship(back_populates="store")


class Listing(Base):
    """
    Listing refers to a specific variant of a product within a shop
    """

    __tablename__ = "listings"
    __table_args__ = (UniqueConstraint("store_id", "shop_variant_id"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    shop_product_id: Mapped[int] = mapped_column(BigInteger)
    shop_variant_id: Mapped[int] = mapped_column(BigInteger)
    title: Mapped[str] = mapped_column()
    variant_title: Mapped[str] = mapped_column()
    available: Mapped[bool] = mapped_column()
    quantity: Mapped[int | None] = mapped_column()
    store_id: Mapped[int] = mapped_column(ForeignKey("stores.id"))
    store: Mapped[Store] = relationship(back_populates="listings")
    product_id: Mapped[int | None] = mapped_column(ForeignKey("products.id"))
    product: Mapped["Product | None"] = relationship(back_populates="listings")
    currency: Mapped[str] = mapped_column(default="CAD")
    options: Mapped[list[dict[str, Any]] | None] = mapped_column(JSONB)
    # TODO: image urls (when building frontend)


class Product(Base):
    """
    Product of any type that can be seen in multiple stores
    """

    __tablename__ = "products"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(64), unique=True)
    vendor: Mapped[str] = mapped_column()
    type: Mapped[str]
    listings: Mapped[list["Listing"]] = relationship(back_populates="product")

    __mapper_args__ = {
        "polymorphic_identity": "unclassified",
        "polymorphic_on": "type",
    }


## Product Type Tables


class SwitchType(enum.Enum):
    LINEAR = "linear"
    TACTILE = "tactile"
    CLICKY = "clicky"


class Switch(Product):
    __tablename__ = "switches"

    id: Mapped[int] = mapped_column(ForeignKey("products.id"), primary_key=True)
    switch_type: Mapped[SwitchType | None] = mapped_column(
        SQLEnum(SwitchType, native_enum=False, create_constraint=True, values_callable=_enum_values)
    )

    __mapper_args__ = {
        "polymorphic_identity": "switch",
    }


class KeyboardLayout(enum.Enum):
    SIXTY = "60%"
    SIXTY_FIVE = "65%"
    SEVENTY_FIVE = "75%"
    TKL = "tkl"
    FULL_SIZE = "full-size"
    MAC = "mac"
    SPLIT = "split"


class KeyboardCategories(enum.Enum):
    KIT = "kit"
    PREBUILT = "prebuilt"


class Keyboard(Product):
    __tablename__ = "keyboards"

    id: Mapped[int] = mapped_column(ForeignKey("products.id"), primary_key=True)
    size: Mapped[KeyboardLayout] = mapped_column(
        SQLEnum(
            KeyboardLayout, native_enum=False, create_constraint=True, values_callable=_enum_values
        )
    )
    category: Mapped[KeyboardCategories] = mapped_column(
        SQLEnum(
            KeyboardCategories,
            native_enum=False,
            create_constraint=True,
            values_callable=_enum_values,
        )
    )

    __mapper_args__ = {
        "polymorphic_identity": "keyboard",
    }


class Keycaps(Product):
    __tablename__ = "keycaps"

    id: Mapped[int] = mapped_column(ForeignKey("products.id"), primary_key=True)
    variant: Mapped[str] = mapped_column()

    __mapper_args__ = {
        "polymorphic_identity": "keycaps",
    }


## Remaining tables


class PriceHistory(Base):
    __tablename__ = "price_history"
    __table_args__ = (
        Index("ix_price_history_listing_id_observed_at", "listing_id", "observed_at"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    price: Mapped[Decimal] = mapped_column(Numeric(10, 2))
    observed_at: Mapped[datetime.datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )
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
