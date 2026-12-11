# Switch finder

Find mechanical keyboard switches across Canadian stores and compare the real price per switch, in CAD.

Phase 1 of a Canadian keyboard build planner. A scheduled job reads each store's public Shopify
product feed, works out which listings are the same switch, normalizes prices to CAD per switch,
and stores the history in Postgres. A small web app lets you search it.

## Stores

DeskHero, BeaverKeys, Toronto Keyboardman, RNDKBD, Shockport, Mino Keys, Keyspresso,
Clickety Split, Keychron Canada. See `src/switchfinder/fetcher/stores.py`.

## Stack

Python 3.12, [uv](https://docs.astral.sh/uv/), FastAPI + Jinja templates, httpx, psycopg 3,
Postgres 17, plain-SQL migrations with dbmate, ruff, mypy, pytest, GitHub Actions.

## Getting started

```sh
cp .env.example .env
make setup        # uv sync
make up           # Postgres + migrations + web at http://localhost:8000
make fetch        # one fetch run (saves raw feeds to data/raw/)
make check        # lint, types, tests
```

Without Docker for the app: `make dev` runs only Postgres in Docker and the web app with reload.
To just download feeds: `uv run switchfinder-fetch --fetch-only --store deskhero`.

## Layout

```
src/switchfinder/
  fetcher/      feed download (stores.py, shopify.py) and the job entry point (__main__.py)
  pipeline/     core logic: extract, matching, normalize, store      <- TODO(sanuj)
  web/          FastAPI app, templates, read queries (queries.py)     <- queries TODO(sanuj)
  config.py     settings from env / .env
  db.py         Postgres connection
migrations/     dbmate SQL migrations (empty: schema TODO(sanuj))
tests/
```

## Status

Scaffolding is done. Still to build, marked `TODO(sanuj)` in the code (`grep -rn "TODO(sanuj)"`):

1. Schema (`migrations/`)
2. Switch extraction from feeds (`pipeline/extract.py`)
3. Cross-store matching (`pipeline/matching.py`)
4. Price-per-switch normalization (`pipeline/normalize.py`)
5. Persistence and read queries (`pipeline/store.py`, `web/queries.py`)
