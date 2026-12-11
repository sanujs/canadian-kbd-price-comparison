"""Download a Shopify store's public product feed. Plumbing only: no parsing of switches here."""

import time
from typing import Any

import httpx

from switchfinder.fetcher.stores import Store

PAGE_LIMIT = 250  # Shopify's maximum for /products.json
MAX_PAGES = 100  # safety stop

Product = dict[str, Any]


def fetch_products(client: httpx.Client, store: Store, delay_seconds: float = 1.0) -> list[Product]:
    """Return every product in the store's /products.json feed, following page numbers."""
    products: list[Product] = []
    for page in range(1, MAX_PAGES + 1):
        resp = client.get(
            f"{store.base_url}/products.json",
            params={"limit": PAGE_LIMIT, "page": page},
        )
        resp.raise_for_status()
        batch: list[Product] = resp.json().get("products", [])
        if not batch:
            break
        products.extend(batch)
        if len(batch) < PAGE_LIMIT:
            break
        time.sleep(delay_seconds)
    return products
