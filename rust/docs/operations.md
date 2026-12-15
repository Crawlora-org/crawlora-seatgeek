# Crawlora SeatGeek Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `13`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| seatgeek | `seatgeek.categories` | `seatgeek-categories` | `GET /seatgeek/categories` | none | `ApiKeyAuth` | `SeatgeekCategoriesResponse` |  |
| seatgeek | `seatgeek.cities` | `seatgeek-cities` | `GET /seatgeek/cities` | none | `ApiKeyAuth` | `SeatgeekCitiesResponse` |  |
| seatgeek | `seatgeek.event` | `seatgeek-event` | `GET /seatgeek/event` | `id` (query i64 required) | `ApiKeyAuth` | `SeatgeekEventResponse` |  |
| seatgeek | `seatgeek.events_by_category` | `seatgeek-events-by-category` | `GET /seatgeek/events-by-category` | `taxonomy_id` (query i64 required)<br>`page` (query i64)<br>`per_page` (query i64) | `ApiKeyAuth` | `SeatgeekEventsByCategoryResponse` |  |
| seatgeek | `seatgeek.events_near` | `seatgeek-events-near` | `GET /seatgeek/events-near` | `lat` (query f64 required)<br>`lon` (query f64 required)<br>`page` (query i64)<br>`per_page` (query i64) | `ApiKeyAuth` | `SeatgeekEventsNearResponse` |  |
| seatgeek | `seatgeek.performer` | `seatgeek-performer` | `GET /seatgeek/performer` | `id` (query i64 required) | `ApiKeyAuth` | `SeatgeekPerformerResponse` |  |
| seatgeek | `seatgeek.performer_events` | `seatgeek-performer-events` | `GET /seatgeek/performer-events` | `performer_id` (query i64 required)<br>`page` (query i64)<br>`per_page` (query i64) | `ApiKeyAuth` | `SeatgeekPerformerEventsResponse` |  |
| seatgeek | `seatgeek.performers` | `seatgeek-performers` | `GET /seatgeek/performers` | `q` (query String)<br>`taxonomy_id` (query i64)<br>`slug` (query String)<br>`ids` (query String)<br>`sort` (query String enum{score.desc, score.asc})<br>`page` (query i64)<br>`per_page` (query i64) | `ApiKeyAuth` | `SeatgeekPerformersResponse` |  |
| seatgeek | `seatgeek.search` | `seatgeek-search` | `GET /seatgeek/search` | `q` (query String required)<br>`limit` (query i64) | `ApiKeyAuth` | `SeatgeekSearchResponse` |  |
| seatgeek | `seatgeek.trending` | `seatgeek-trending` | `GET /seatgeek/trending` | `lat` (query f64 required)<br>`lon` (query f64 required) | `ApiKeyAuth` | `SeatgeekTrendingResponse` |  |
| seatgeek | `seatgeek.venue` | `seatgeek-venue` | `GET /seatgeek/venue` | `id` (query i64 required) | `ApiKeyAuth` | `SeatgeekVenueResponse` |  |
| seatgeek | `seatgeek.venue_events` | `seatgeek-venue-events` | `GET /seatgeek/venue-events` | `venue_id` (query i64 required)<br>`page` (query i64)<br>`per_page` (query i64) | `ApiKeyAuth` | `SeatgeekVenueEventsResponse` |  |
| seatgeek | `seatgeek.venues` | `seatgeek-venues` | `GET /seatgeek/venues` | `q` (query String)<br>`city` (query String)<br>`state` (query String)<br>`country` (query String)<br>`postal_code` (query String)<br>`lat` (query f64)<br>`lon` (query f64)<br>`range` (query String)<br>`slug` (query String)<br>`ids` (query String)<br>`sort` (query String enum{score.desc, score.asc})<br>`page` (query i64)<br>`per_page` (query i64) | `ApiKeyAuth` | `SeatgeekVenuesResponse` |  |
