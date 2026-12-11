from typing import Any

from switchfinder.repositories.switches import SwitchRepository


class SwitchSearchService:
    def __init__(self, switches: SwitchRepository) -> None:
        self.switches = switches

    def search(self, q: str | None) -> list[dict[str, Any]]:
        # TODO(sanuj): rules that aren't SQL belong here, e.g. trimming/normalizing the query,
        # hiding group buys, or ranking exact matches first.
        query = q.strip() if q else None
        return self.switches.search(query or None)
