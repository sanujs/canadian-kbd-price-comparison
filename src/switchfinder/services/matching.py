"""Decide which listings across stores are the same switch.

TODO(sanuj): Phase 0 matched on normalized titles (see normalize.py in the project files) and found
88 switches at 2+ stores. Things to handle: brand prefixes ("Gateron", "GTR"), colour names,
"V2"/"Pro", pack-size text in the title, and group-buy listings that look in stock.
"""

from typing import Any

from switchfinder.services.extract import SwitchListing


def match_listings(listings: list[SwitchListing]) -> list[Any]:
    raise NotImplementedError("TODO(sanuj): group listings into canonical switches")
