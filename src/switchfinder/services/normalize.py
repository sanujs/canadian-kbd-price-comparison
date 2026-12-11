"""Turn each listing's price into a comparable per-switch price in CAD.

TODO(sanuj): parse pack size from variant/title ("70 pcs", "x10", "Pack of 35"), handle feeds with
no pack size (RNDKBD in Phase 0), and decide how to round. Use Decimal, never float, for money.
"""

from typing import Any


def normalize_prices(matched: list[Any]) -> list[Any]:
    raise NotImplementedError("TODO(sanuj): compute CAD price per switch")
