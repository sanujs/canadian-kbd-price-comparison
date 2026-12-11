"""Pick the switch listings out of a store's full product feed.

TODO(sanuj): Phase 0's extract.py (in the project files) is a rough starting point:
product_type checks plus title keyword exclusions (pullers, testers, films, springs...).
Decide what a "listing" looks like (one per variant? per product?) and define it below.
"""

from dataclasses import dataclass
from typing import Any

from switchfinder.fetcher.stores import Store


@dataclass
class SwitchListing:
    """TODO(sanuj): the fields you need. A starting guess is in the comments."""

    store_slug: str
    # title: str
    # vendor: str
    # handle: str            -> product URL is f"{store.base_url}/products/{handle}"
    # variant_title: str     -> often holds the pack size ("70 pcs", "x10")
    # price_cad: Decimal
    # available: bool


def extract_switch_listings(store: Store, products: list[dict[str, Any]]) -> list[SwitchListing]:
    raise NotImplementedError("TODO(sanuj): filter the feed down to switch listings")
