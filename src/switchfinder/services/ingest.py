from typing import Any

from sqlalchemy.orm import Session

from switchfinder.fetcher.stores import Store
from switchfinder.repositories.listings import ListingRepository
from switchfinder.services import extract, matching, normalize


class IngestService:
    """Turns one store's raw feed into saved listings. One store = one transaction."""

    def __init__(self, session: Session, listings: ListingRepository) -> None:
        self.session = session
        self.listings = listings

    def ingest(self, store: Store, products: list[dict[str, Any]]) -> None:
        with self.session.begin():
            found = extract.extract_switch_listings(store, products)  # TODO(sanuj)
            matched = matching.match_listings(found)  # TODO(sanuj)
            priced = normalize.normalize_prices(matched)  # TODO(sanuj)
            self.listings.save(priced)  # TODO(sanuj)
