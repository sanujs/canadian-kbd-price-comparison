from fastapi.testclient import TestClient

from switchfinder import db
from switchfinder.web.app import app

client = TestClient(app)


def test_healthz_reports_db_status(monkeypatch):
    monkeypatch.setattr(db, "ping", lambda: True)
    assert client.get("/healthz").json() == {"ok": True, "db": "up"}
    monkeypatch.setattr(db, "ping", lambda: False)
    assert client.get("/healthz").status_code == 503


def test_index_renders_with_no_data():
    resp = client.get("/", params={"q": "oil king"})
    assert resp.status_code == 200
    assert "No switches yet" in resp.text
