# SeatGeek clients for Crawlora

Official Crawlora client packages for the hosted SeatGeek API. Access 13 API endpoints covering event search, performers, venues, taxonomies, and nearby event listings from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape SeatGeek locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by SeatGeek or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=seatgeek-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=seatgeek-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=seatgeek-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=seatgeek-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/seatgeek`](javascript/README.md)
- Python: [`crawlora-seatgeek`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-seatgeek`](go.mod)
- Ruby: [`crawlora-seatgeek`](ruby/README.md)
- Java: [`net.crawlora:crawlora-seatgeek:0.1.0`](java/README.md)
- PHP: [`crawlora/seatgeek`](php/README.md)
- Rust: [`crawlora-seatgeek`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=seatgeek-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=seatgeek-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=seatgeek-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 13 selected public SeatGeek API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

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

## License

MIT. See [LICENSE](LICENSE).
