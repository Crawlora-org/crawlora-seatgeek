import os

from crawlora_seatgeek import SeatGeekClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with SeatGeekClient(api_key=api_key) as client:
    search = client.search(q='basketball', limit=3)
    print('search', search)
    categories = client.categories()
    print('categories', categories)
