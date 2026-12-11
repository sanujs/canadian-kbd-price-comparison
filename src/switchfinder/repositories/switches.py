"""Read side: canonical switches and their best prices.

TODO(sanuj): write the queries once the models exist. Until then search returns no rows so the
pages render.
"""

from typing import Any

from switchfinder.repositories.base import Repository


class SwitchRepository(Repository):
    def search(self, q: str | None) -> list[dict[str, Any]]:
        # TODO(sanuj): select switches matching q with the cheapest in-stock CAD price per switch,
        # e.g. self.session.execute(select(...).where(...)).all()
        return []
