# SeatGeek API endpoint reference and client usage

This reference lists all 13 public SeatGeek API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/seatgeek`, `crawlora-seatgeek`, and `crawlora-seatgeek` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape SeatGeek locally; Crawlora is independent from and not endorsed by SeatGeek or its owners.

The package tracks the public API contract revision `sha256:393c19d54f480bd59760d03c462463f655c604cd61022164df595ecd0ec24cd7` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `seatgeek`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `categories` | `categories` | `seatgeek.categories` | `GET /seatgeek/categories` | — | List SeatGeek's event categories |
| `cities` | `cities` | `seatgeek.cities` | `GET /seatgeek/cities` | — | List SeatGeek's curated metro areas |
| `event` | `event` | `seatgeek.event` | `GET /seatgeek/event` | `id` (query, required) | Get a SeatGeek event's detail |
| `eventsByCategory` | `events_by_category` | `seatgeek.events_by_category` | `GET /seatgeek/events-by-category` | `taxonomy_id` (query, required), `page` (query, optional), `per_page` (query, optional) | Browse SeatGeek events by category |
| `eventsNear` | `events_near` | `seatgeek.events_near` | `GET /seatgeek/events-near` | `lat` (query, required), `lon` (query, required), `page` (query, optional), `per_page` (query, optional) | Browse SeatGeek events near a coordinate |
| `performer` | `performer` | `seatgeek.performer` | `GET /seatgeek/performer` | `id` (query, required) | Get a SeatGeek performer's detail |
| `performerEvents` | `performer_events` | `seatgeek.performer_events` | `GET /seatgeek/performer-events` | `performer_id` (query, required), `page` (query, optional), `per_page` (query, optional) | Get a SeatGeek performer's event schedule |
| `performers` | `performers` | `seatgeek.performers` | `GET /seatgeek/performers` | `q` (query, optional), `taxonomy_id` (query, optional), `slug` (query, optional), `ids` (query, optional), `sort` (query, optional; values: `score.desc`, `score.asc`), `page` (query, optional), `per_page` (query, optional) | List SeatGeek performers |
| `search` | `search` | `seatgeek.search` | `GET /seatgeek/search` | `q` (query, required), `limit` (query, optional) | Search SeatGeek events, performers, and venues |
| `trending` | `trending` | `seatgeek.trending` | `GET /seatgeek/trending` | `lat` (query, required), `lon` (query, required) | Get SeatGeek's trending-near-you events |
| `venue` | `venue` | `seatgeek.venue` | `GET /seatgeek/venue` | `id` (query, required) | Get a SeatGeek venue's detail |
| `venueEvents` | `venue_events` | `seatgeek.venue_events` | `GET /seatgeek/venue-events` | `venue_id` (query, required), `page` (query, optional), `per_page` (query, optional) | Get a SeatGeek venue's event schedule |
| `venues` | `venues` | `seatgeek.venues` | `GET /seatgeek/venues` | `q` (query, optional), `city` (query, optional), `state` (query, optional), `country` (query, optional), `postal_code` (query, optional), `lat` (query, optional), `lon` (query, optional), `range` (query, optional), `slug` (query, optional), `ids` (query, optional), `sort` (query, optional; values: `score.desc`, `score.asc`), `page` (query, optional), `per_page` (query, optional) | List SeatGeek venues |

## Client forms

- JavaScript: import `SeatGeekClient` (also exported as `Client`) from `@crawlora-org/seatgeek`; use `new SeatGeekClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `SeatGeekClient` (also exported as `Client`) from `crawlora_seatgeek`; use `with SeatGeekClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncSeatGeekClient`, used with `async with` and `await`.
- Rust: add `crawlora-seatgeek` with Cargo; import `Client` and the generated operation parameter struct, then call `client.seatgeek.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-seatgeek/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
