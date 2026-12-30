.PHONY: setup up down migrate downgrade revision psql fetch dev test lint fmt check

setup:            ## install deps
	uv sync
up:               ## start Postgres, run migrations, start web on :8000
	docker compose up -d --build web
down:
	docker compose down
migrate:          ## apply migrations to the compose Postgres
	uv run alembic upgrade head
downgrade:        ## roll back the latest migration
	uv run alembic downgrade -1
revision:         ## make revision m="create switches"
	uv run alembic revision --autogenerate -m "$(m)"
psql:             ## open a psql shell on the compose Postgres
	docker compose exec db psql -U switchfinder -d switchfinder
fetch:            ## run the fetch job once
	docker compose run --rm fetcher
dev:              ## web app with reload, against the compose Postgres
	docker compose up -d db && uv run alembic upgrade head && uv run uvicorn switchfinder.web.app:app --reload
test:
	uv run pytest
lint:
	uv run ruff check . && uv run ruff format --check . && uv run mypy
fmt:
	uv run ruff format . && uv run ruff check --fix .
check: lint test
