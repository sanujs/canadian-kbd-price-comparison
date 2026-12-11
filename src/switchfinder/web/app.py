"""Web app: `uv run uvicorn switchfinder.web.app:app --reload`."""

from pathlib import Path
from typing import Annotated

from fastapi import Depends, FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from switchfinder import db
from switchfinder.fetcher.stores import STORES
from switchfinder.web import queries

HERE = Path(__file__).parent

app = FastAPI(title="Switch finder")
app.mount("/static", StaticFiles(directory=HERE / "static"), name="static")
templates = Jinja2Templates(directory=HERE / "templates")

DbSession = Annotated[Session, Depends(db.get_session)]


@app.get("/healthz")
def healthz() -> JSONResponse:
    ok = db.ping()
    return JSONResponse({"ok": ok, "db": "up" if ok else "down"}, status_code=200 if ok else 503)


@app.get("/", response_class=HTMLResponse)
def index(request: Request, session: DbSession, q: str | None = None) -> HTMLResponse:
    results = queries.search_switches(session, q)
    return templates.TemplateResponse(
        request, "index.html", {"q": q or "", "results": results, "stores": STORES}
    )
