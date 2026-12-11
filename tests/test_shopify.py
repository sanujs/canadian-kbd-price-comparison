import httpx

from switchfinder.fetcher.shopify import PAGE_LIMIT, fetch_products
from switchfinder.fetcher.stores import Store

STORE = Store("test", "Test", "https://example.test")


def test_follows_pages_until_short_page():
    pages = {1: PAGE_LIMIT, 2: 3}
    seen = []

    def handler(request: httpx.Request) -> httpx.Response:
        page = int(request.url.params["page"])
        seen.append(page)
        n = pages.get(page, 0)
        return httpx.Response(200, json={"products": [{"id": i} for i in range(n)]})

    with httpx.Client(transport=httpx.MockTransport(handler)) as client:
        products = fetch_products(client, STORE, delay_seconds=0)

    assert len(products) == PAGE_LIMIT + 3
    assert seen == [1, 2]
