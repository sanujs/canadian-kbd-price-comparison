"""Tests for Sanuj's core logic. Replace the skips with real cases as you build each piece.

Tip: copy a few real products from data/raw/ into tests/fixtures/ and assert on them.
"""

import pytest


@pytest.mark.skip(reason="TODO(sanuj): services.extract.extract_switch_listings")
def test_extract_drops_non_switch_products(): ...


@pytest.mark.skip(reason="TODO(sanuj): services.matching.match_listings")
def test_same_switch_at_two_stores_matches(): ...


@pytest.mark.skip(reason="TODO(sanuj): services.normalize.normalize_prices")
def test_pack_of_70_price_per_switch(): ...
