"""Write pipeline results to Postgres.

TODO(sanuj): depends on your schema in migrations/. Use switchfinder.db.connect().
"""

from typing import Any


def save(rows: list[Any]) -> None:
    raise NotImplementedError("TODO(sanuj): upsert switches, listings and price history")
