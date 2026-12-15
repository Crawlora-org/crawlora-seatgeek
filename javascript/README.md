# @crawlora-org/seatgeek — SeatGeek API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted SeatGeek API.
It exposes 13 API endpoints for event search, performers, venues, taxonomies, and nearby event listings through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=seatgeek-javascript-homepage). It does not run a browser or scrape SeatGeek locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by SeatGeek or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=seatgeek-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=seatgeek-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=seatgeek-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=seatgeek-javascript-pricing)

## Install

```sh
npm install @crawlora-org/seatgeek
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=seatgeek-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=seatgeek-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { SeatGeekClient } from "@crawlora-org/seatgeek";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new SeatGeekClient({ apiKey });
const result1 = await client.search({ q: "basketball", limit: 3 });
console.log(result1);
const result2 = await client.categories({});
console.log(result2);
```

The client also exports `Client` as an alias for `SeatGeekClient`. Operation
methods are available directly in camelCase and through the `seatgeek`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-seatgeek/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-seatgeek/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported SeatGeek API endpoints

This package exposes each route below as a direct method and through the `seatgeek` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-seatgeek/blob/main/docs/usage.md) for complete input details.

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

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
