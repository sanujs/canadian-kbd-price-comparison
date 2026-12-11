from typing import Any

from fastapi.testclient import TestClient

from switchfinder import db
from switchfinder.web.app import app
from switchfinder.web.deps import get_search_service


class FakeSearchService:
    def __init__(self, rows: list[dict[str, Any]]) -> None:
        self.rows = rows
        self.queries: list[str | None] = []

    def search(self, q: str | None) -> list[dict[str, Any]]:
        self.queries.append(q)
        return self.rows


client = TestClient(app)


def test_healthz_reports_db_status(monkeypatch):
    monkeypatch.setattr(db, "ping", lambda: True)
    assert client.get("/healthz").json() == {"ok": True, "db": "up"}
    monkeypatch.setattr(db, "ping", lambda: False)
    assert client.get("/healthz").status_code == 503


def test_index_renders_with_no_data():
    fake = FakeSearchService([])
    app.dependency_overrides[get_search_service] = lambda: fake
    try:
        resp = client.get("/", params={"q": "oil king"})
    finally:
        app.dependency_overrides.clear()
    assert resp.status_code == 200
    assert "No switches yet" in resp.text
    assert fake.queries == ["oil king"]


def test_index_renders_results():
    row = {"name": "Gateron Oil King", "price_per_switch": "0.65", "store": "DeskHero"}
    app.dependency_overrides[get_search_service] = lambda: FakeSearchService([row])
    try:
        resp = client.get("/")
    finally:
        app.dependency_overrides.clear()
    assert "Gateron Oil King" in resp.text
