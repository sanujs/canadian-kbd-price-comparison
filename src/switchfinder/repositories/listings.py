"""Write side: store listings and their price observations.

TODO(sanuj): depends on your models in switchfinder/models.py.
"""

from typing import Any

from switchfinder.repositories.base import Repository


class ListingRepository(Repository):
    def save(self, rows: list[Any]) -> None:
        """Upsert listings and record this run's price/stock observations.

        TODO(sanuj): e.g. postgresql insert(...).on_conflict_do_update(...) via self.session.
        Don't commit here; IngestService commits once per store.
        """
        raise NotImplementedError("TODO(sanuj): upsert switches, listings and price history")
