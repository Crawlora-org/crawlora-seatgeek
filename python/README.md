# crawlora-seatgeek — SeatGeek API client for Python

Python client for Crawlora's hosted SeatGeek API. It exposes 13 API endpoints covering event search, performers, venues, taxonomies, and nearby event listings. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=seatgeek-python-homepage); the package does not run a browser or scrape
SeatGeek locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
SeatGeek or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=seatgeek-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=seatgeek-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=seatgeek-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=seatgeek-python-pricing)

## Install

```sh
python -m pip install crawlora-seatgeek
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=seatgeek-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=seatgeek-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_seatgeek import SeatGeekClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with SeatGeekClient(api_key=api_key) as client:
    result_1 = client.search(q='basketball', limit=3)
    print(result_1)
    result_2 = client.categories()
    print(result_2)
```

The package also exports `Client` as an alias for `SeatGeekClient`. Operation
methods are available directly in snake_case and through the `seatgeek`
group. The async package client is `AsyncSeatGeekClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-seatgeek/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-seatgeek/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_seatgeek import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.search(q='basketball', limit=3)
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-seatgeek/blob/main/examples/python.py) for a complete usage example.

## Supported SeatGeek API endpoints

This package exposes every route below through direct snake_case methods and the `seatgeek` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-seatgeek/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/seatgeek/categories` | `seatgeek-categories` | List SeatGeek's event categories |
| `GET` | `/seatgeek/cities` | `seatgeek-cities` | List SeatGeek's curated metro areas |
| `GET` | `/seatgeek/event` | `seatgeek-event` | Get a SeatGeek event's detail |
| `GET` | `/seatgeek/events-by-category` | `seatgeek-events-by-category` | Browse SeatGeek events by category |
| `GET` | `/seatgeek/events-near` | `seatgeek-events-near` | Browse SeatGeek events near a coordinate |
| `GET` | `/seatgeek/performer` | `seatgeek-performer` | Get a SeatGeek performer's detail |
| `GET` | `/seatgeek/performer-events` | `seatgeek-performer-events` | Get a SeatGeek performer's event schedule |
| `GET` | `/seatgeek/performers` | `seatgeek-performers` | List SeatGeek performers |
| `GET` | `/seatgeek/search` | `seatgeek-search` | Search SeatGeek events, performers, and venues |
| `GET` | `/seatgeek/trending` | `seatgeek-trending` | Get SeatGeek's trending-near-you events |
| `GET` | `/seatgeek/venue` | `seatgeek-venue` | Get a SeatGeek venue's detail |
| `GET` | `/seatgeek/venue-events` | `seatgeek-venue-events` | Get a SeatGeek venue's event schedule |
| `GET` | `/seatgeek/venues` | `seatgeek-venues` | List SeatGeek venues |

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
