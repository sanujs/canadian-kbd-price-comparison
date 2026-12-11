"""Scheduled fetch job: `uv run switchfinder-fetch` or `python -m switchfinder.fetcher`.

Flow: download raw feeds -> save a raw snapshot -> IngestService (extract -> match -> normalize
-> save). The ingest steps are TODO(sanuj).
"""

import argparse
import datetime as dt
import json
import logging
import sys
from pathlib import Path

import httpx

from switchfinder.config import get_settings
from switchfinder.db import get_sessionmaker
from switchfinder.fetcher.shopify import fetch_products
from switchfinder.fetcher.stores import STORES
from switchfinder.repositories.listings import ListingRepository
from switchfinder.services.ingest import IngestService

log = logging.getLogger("switchfinder.fetcher")


def save_snapshot(raw_dir: Path, slug: str, products: list[dict[str, object]]) -> Path:
    """Keep the untouched feed on disk so you can re-run the pipeline without re-fetching."""
    day = dt.datetime.now(dt.UTC).strftime("%Y-%m-%d")
    path = raw_dir / day / f"{slug}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({"products": products}))
    return path


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--raw-dir", type=Path, default=Path("data/raw"))
    parser.add_argument("--store", action="append", help="only fetch these store slugs")
    parser.add_argument("--fetch-only", action="store_true", help="save raw feeds and stop")
    args = parser.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")

    settings = get_settings()
    stores = [s for s in STORES if not args.store or s.slug in args.store]
    failures = 0

    with httpx.Client(
        headers={"User-Agent": settings.user_agent}, timeout=30, follow_redirects=True
    ) as client:
        for s in stores:
            try:
                products = fetch_products(client, s, settings.fetch_delay_seconds)
            except httpx.HTTPError as exc:
                log.error("%s: fetch failed: %s", s.slug, exc)
                failures += 1
                continue
            path = save_snapshot(args.raw_dir, s.slug, products)
            log.info("%s: %d products -> %s", s.slug, len(products), path)
            if args.fetch_only:
                continue

            with get_sessionmaker()() as session:
                IngestService(session, ListingRepository(session)).ingest(s, products)

    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
