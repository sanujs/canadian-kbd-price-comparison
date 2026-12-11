"""Read-side queries for the web app.

TODO(sanuj): write these once the schema exists. Until then they return empty results so the
pages render.
"""

from typing import Any


def search_switches(q: str | None) -> list[dict[str, Any]]:
    # TODO(sanuj): SELECT switches matching q with the cheapest in-stock CAD price per switch.
    return []
