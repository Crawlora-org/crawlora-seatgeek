# Crawlora SeatGeek JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `13`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| seatgeek | `seatgeek.categories` | `seatgeek-categories` | `GET /seatgeek/categories` | none | `ApiKeyAuth` | `SeatgeekCategoriesResponse` |  |
| seatgeek | `seatgeek.cities` | `seatgeek-cities` | `GET /seatgeek/cities` | none | `ApiKeyAuth` | `SeatgeekCitiesResponse` |  |
| seatgeek | `seatgeek.event` | `seatgeek-event` | `GET /seatgeek/event` | `id` (query number required) | `ApiKeyAuth` | `SeatgeekEventResponse` |  |
| seatgeek | `seatgeek.eventsByCategory` | `seatgeek-events-by-category` | `GET /seatgeek/events-by-category` | `taxonomy_id` (query number required)<br>`page` (query number)<br>`per_page` (query number) | `ApiKeyAuth` | `SeatgeekEventsByCategoryResponse` |  |
| seatgeek | `seatgeek.eventsNear` | `seatgeek-events-near` | `GET /seatgeek/events-near` | `lat` (query number required)<br>`lon` (query number required)<br>`page` (query number)<br>`per_page` (query number) | `ApiKeyAuth` | `SeatgeekEventsNearResponse` |  |
| seatgeek | `seatgeek.performer` | `seatgeek-performer` | `GET /seatgeek/performer` | `id` (query number required) | `ApiKeyAuth` | `SeatgeekPerformerResponse` |  |
| seatgeek | `seatgeek.performerEvents` | `seatgeek-performer-events` | `GET /seatgeek/performer-events` | `performer_id` (query number required)<br>`page` (query number)<br>`per_page` (query number) | `ApiKeyAuth` | `SeatgeekPerformerEventsResponse` |  |
| seatgeek | `seatgeek.performers` | `seatgeek-performers` | `GET /seatgeek/performers` | `q` (query string)<br>`taxonomy_id` (query number)<br>`slug` (query string)<br>`ids` (query string)<br>`sort` (query "score.desc" \| "score.asc")<br>`page` (query number)<br>`per_page` (query number) | `ApiKeyAuth` | `SeatgeekPerformersResponse` |  |
| seatgeek | `seatgeek.search` | `seatgeek-search` | `GET /seatgeek/search` | `q` (query string required)<br>`limit` (query number) | `ApiKeyAuth` | `SeatgeekSearchResponse` |  |
| seatgeek | `seatgeek.trending` | `seatgeek-trending` | `GET /seatgeek/trending` | `lat` (query number required)<br>`lon` (query number required) | `ApiKeyAuth` | `SeatgeekTrendingResponse` |  |
| seatgeek | `seatgeek.venue` | `seatgeek-venue` | `GET /seatgeek/venue` | `id` (query number required) | `ApiKeyAuth` | `SeatgeekVenueResponse` |  |
| seatgeek | `seatgeek.venueEvents` | `seatgeek-venue-events` | `GET /seatgeek/venue-events` | `venue_id` (query number required)<br>`page` (query number)<br>`per_page` (query number) | `ApiKeyAuth` | `SeatgeekVenueEventsResponse` |  |
| seatgeek | `seatgeek.venues` | `seatgeek-venues` | `GET /seatgeek/venues` | `q` (query string)<br>`city` (query string)<br>`state` (query string)<br>`country` (query string)<br>`postal_code` (query string)<br>`lat` (query number)<br>`lon` (query number)<br>`range` (query string)<br>`slug` (query string)<br>`ids` (query string)<br>`sort` (query "score.desc" \| "score.asc")<br>`page` (query number)<br>`per_page` (query number) | `ApiKeyAuth` | `SeatgeekVenuesResponse` |  |
