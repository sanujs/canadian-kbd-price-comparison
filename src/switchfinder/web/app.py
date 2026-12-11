"""Web app: `uv run uvicorn switchfinder.web.app:app --reload`."""

from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from switchfinder import db
from switchfinder.fetcher.stores import STORES
from switchfinder.web.deps import SearchService

HERE = Path(__file__).parent

app = FastAPI(title="Switch finder")
app.mount("/static", StaticFiles(directory=HERE / "static"), name="static")
templates = Jinja2Templates(directory=HERE / "templates")


@app.get("/healthz")
def healthz() -> JSONResponse:
    ok = db.ping()
    return JSONResponse({"ok": ok, "db": "up" if ok else "down"}, status_code=200 if ok else 503)


@app.get("/", response_class=HTMLResponse)
def index(request: Request, search: SearchService, q: str | None = None) -> HTMLResponse:
    results = search.search(q)
    return templates.TemplateResponse(
        request, "index.html", {"q": q or "", "results": results, "stores": STORES}
    )
