from typing import Any, cast

from switchfinder.repositories.switches import SwitchRepository
from switchfinder.services.search import SwitchSearchService


class FakeSwitchRepository:
    def __init__(self) -> None:
        self.calls: list[str | None] = []

    def search(self, q: str | None) -> list[dict[str, Any]]:
        self.calls.append(q)
        return []


def test_search_trims_query_and_treats_blank_as_none():
    repo = FakeSwitchRepository()
    service = SwitchSearchService(cast(SwitchRepository, repo))
    service.search("  oil king ")
    service.search("   ")
    service.search(None)
    assert repo.calls == ["oil king", None, None]
