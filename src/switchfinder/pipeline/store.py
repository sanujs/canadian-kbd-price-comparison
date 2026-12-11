"""Write pipeline results to Postgres.

TODO(sanuj): depends on your models in switchfinder/models.py. Open a session with
`with get_sessionmaker()() as session, session.begin(): ...` so the whole run commits or
rolls back together.
"""

from typing import Any


def save(rows: list[Any]) -> None:
    raise NotImplementedError("TODO(sanuj): upsert switches, listings and price history")
