"""Read-side queries for the web app.

TODO(sanuj): write these once the models exist. Until then they return empty results so the
pages render.
"""

from typing import Any

from sqlalchemy.orm import Session


def search_switches(session: Session, q: str | None) -> list[dict[str, Any]]:
    # TODO(sanuj): select switches matching q with the cheapest in-stock CAD price per switch,
    # e.g. session.execute(select(...).where(...)).all()
    return []
