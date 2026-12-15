from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelSeatgeekVenuesResponseDoc = TypedDict('ModelSeatgeekVenuesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSeatgeekVenuesResult],
    'msg': NotRequired[str],
}, total=False)

ModelSeatgeekVenuesResult = TypedDict('ModelSeatgeekVenuesResult', {
    'extras': NotRequired[dict[str, Any]],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'total': NotRequired[int],
    'venues': NotRequired[list[ModelSeatgeekVenue]],
}, total=False)

ModelSeatgeekVenue = TypedDict('ModelSeatgeekVenue', {
    'capacity': NotRequired[int],
    'city': NotRequired[str],
    'country': NotRequired[str],
    'display_location': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'has_upcoming_events': NotRequired[bool],
    'id': NotRequired[int],
    'location': NotRequired[ModelSeatgeekGeoLocation],
    'name': NotRequired[str],
    'num_upcoming_events': NotRequired[int],
    'popularity': NotRequired[float],
    'postal_code': NotRequired[str],
    'score': NotRequired[float],
    'slug': NotRequired[str],
    'state': NotRequired[str],
    'stats': NotRequired[ModelSeatgeekVenueStats],
    'timezone': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelSeatgeekVenueStats = TypedDict('ModelSeatgeekVenueStats', {
    'event_count': NotRequired[int],
}, total=False)

ModelSeatgeekGeoLocation = TypedDict('ModelSeatgeekGeoLocation', {
    'lat': NotRequired[float],
    'lon': NotRequired[float],
}, total=False)

ModelSeatgeekVenueEventsResponseDoc = TypedDict('ModelSeatgeekVenueEventsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSeatgeekVenueEventsResult],
    'msg': NotRequired[str],
}, total=False)

ModelSeatgeekVenueEventsResult = TypedDict('ModelSeatgeekVenueEventsResult', {
    'events': NotRequired[list[ModelSeatgeekEvent]],
    'extras': NotRequired[dict[str, Any]],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'total': NotRequired[int],
    'venue_id': NotRequired[int],
}, total=False)

ModelSeatgeekEvent = TypedDict('ModelSeatgeekEvent', {
    'date_tbd': NotRequired[bool],
    'datetime_local': NotRequired[str],
    'datetime_utc': NotRequired[str],
    'description': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[int],
    'is_open': NotRequired[bool],
    'performers': NotRequired[list[ModelSeatgeekEventPerformer]],
    'popularity': NotRequired[float],
    'score': NotRequired[float],
    'season_stage': NotRequired[str],
    'short_title': NotRequired[str],
    'stats': NotRequired[ModelSeatgeekEventStats],
    'status': NotRequired[str],
    'taxonomies': NotRequired[list[ModelSeatgeekTaxonomy]],
    'time_tbd': NotRequired[bool],
    'title': NotRequired[str],
    'type': NotRequired[str],
    'url': NotRequired[str],
    'venue': NotRequired[ModelSeatgeekVenue],
}, total=False)

ModelSeatgeekTaxonomy = TypedDict('ModelSeatgeekTaxonomy', {
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[int],
    'name': NotRequired[str],
    'parent_id': NotRequired[int],
    'seo_event_type': NotRequired[str],
}, total=False)

ModelSeatgeekEventStats = TypedDict('ModelSeatgeekEventStats', {
    'average_price': NotRequired[float],
    'extras': NotRequired[dict[str, Any]],
    'highest_price': NotRequired[float],
    'listing_count': NotRequired[int],
    'lowest_price': NotRequired[float],
    'lowest_sg_base_price': NotRequired[float],
    'median_price': NotRequired[float],
    'ticket_count': NotRequired[int],
}, total=False)

ModelSeatgeekEventPerformer = TypedDict('ModelSeatgeekEventPerformer', {
    'extras': NotRequired[dict[str, Any]],
    'home_team': NotRequired[bool],
    'id': NotRequired[int],
    'image': NotRequired[str],
    'name': NotRequired[str],
    'primary': NotRequired[bool],
    'type': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelSeatgeekVenueResponseDoc = TypedDict('ModelSeatgeekVenueResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSeatgeekVenue],
    'msg': NotRequired[str],
}, total=False)

ModelSeatgeekTrendingResponseDoc = TypedDict('ModelSeatgeekTrendingResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSeatgeekTrendingResult],
    'msg': NotRequired[str],
}, total=False)

ModelSeatgeekTrendingResult = TypedDict('ModelSeatgeekTrendingResult', {
    'extras': NotRequired[dict[str, Any]],
    'items': NotRequired[list[ModelSeatgeekTrendingItem]],
    'list_display_name': NotRequired[str],
    'list_id': NotRequired[str],
    'list_type': NotRequired[str],
}, total=False)

ModelSeatgeekTrendingItem = TypedDict('ModelSeatgeekTrendingItem', {
    'entity_id': NotRequired[int],
    'entity_image_url': NotRequired[str],
    'entity_name': NotRequired[str],
    'entity_type': NotRequired[str],
    'entity_url': NotRequired[str],
    'event_datetime_local': NotRequired[str],
    'event_datetime_utc': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'lowest_price': NotRequired[float],
    'rank': NotRequired[int],
    'rank_change': NotRequired[int],
}, total=False)

ModelSeatgeekSearchResponseDoc = TypedDict('ModelSeatgeekSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSeatgeekSearchResult],
    'msg': NotRequired[str],
}, total=False)

ModelSeatgeekSearchResult = TypedDict('ModelSeatgeekSearchResult', {
    'events': NotRequired[list[ModelSeatgeekSearchEvent]],
    'extras': NotRequired[dict[str, Any]],
    'performers': NotRequired[list[ModelSeatgeekSearchPerformer]],
    'query': NotRequired[str],
    'venues': NotRequired[list[ModelSeatgeekSearchVenue]],
}, total=False)

ModelSeatgeekSearchVenue = TypedDict('ModelSeatgeekSearchVenue', {
    'capacity': NotRequired[int],
    'display_location': NotRequired[str],
    'event_count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[int],
    'name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelSeatgeekSearchPerformer = TypedDict('ModelSeatgeekSearchPerformer', {
    'event_count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[int],
    'image': NotRequired[str],
    'name': NotRequired[str],
    'short_name': NotRequired[str],
    'type': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelSeatgeekSearchEvent = TypedDict('ModelSeatgeekSearchEvent', {
    'date_tbd': NotRequired[bool],
    'datetime_local': NotRequired[str],
    'datetime_utc': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[int],
    'lowest_price': NotRequired[float],
    'short_title': NotRequired[str],
    'time_tbd': NotRequired[bool],
    'title': NotRequired[str],
    'type': NotRequired[str],
    'url': NotRequired[str],
    'venue_location': NotRequired[str],
    'venue_name': NotRequired[str],
}, total=False)

ModelSeatgeekPerformersResponseDoc = TypedDict('ModelSeatgeekPerformersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSeatgeekPerformersResult],
    'msg': NotRequired[str],
}, total=False)

ModelSeatgeekPerformersResult = TypedDict('ModelSeatgeekPerformersResult', {
    'extras': NotRequired[dict[str, Any]],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'performers': NotRequired[list[ModelSeatgeekPerformer]],
    'total': NotRequired[int],
}, total=False)

ModelSeatgeekPerformer = TypedDict('ModelSeatgeekPerformer', {
    'event_count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'has_upcoming_events': NotRequired[bool],
    'home_venue_id': NotRequired[int],
    'id': NotRequired[int],
    'image': NotRequired[str],
    'name': NotRequired[str],
    'num_upcoming_events': NotRequired[int],
    'popularity': NotRequired[float],
    'score': NotRequired[float],
    'short_name': NotRequired[str],
    'taxonomies': NotRequired[list[ModelSeatgeekTaxonomy]],
    'type': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelSeatgeekPerformerEventsResponseDoc = TypedDict('ModelSeatgeekPerformerEventsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSeatgeekPerformerEventsResult],
    'msg': NotRequired[str],
}, total=False)

ModelSeatgeekPerformerEventsResult = TypedDict('ModelSeatgeekPerformerEventsResult', {
    'events': NotRequired[list[ModelSeatgeekEvent]],
    'extras': NotRequired[dict[str, Any]],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'performer_id': NotRequired[int],
    'total': NotRequired[int],
}, total=False)

ModelSeatgeekPerformerResponseDoc = TypedDict('ModelSeatgeekPerformerResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSeatgeekPerformer],
    'msg': NotRequired[str],
}, total=False)

ModelSeatgeekEventsNearResponseDoc = TypedDict('ModelSeatgeekEventsNearResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSeatgeekEventsNearResult],
    'msg': NotRequired[str],
}, total=False)

ModelSeatgeekEventsNearResult = TypedDict('ModelSeatgeekEventsNearResult', {
    'events': NotRequired[list[ModelSeatgeekEvent]],
    'extras': NotRequired[dict[str, Any]],
    'geolocation': NotRequired[ModelSeatgeekGeoResolved],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'total': NotRequired[int],
}, total=False)

ModelSeatgeekGeoResolved = TypedDict('ModelSeatgeekGeoResolved', {
    'city': NotRequired[str],
    'country': NotRequired[str],
    'display_name': NotRequired[str],
    'range': NotRequired[str],
    'state': NotRequired[str],
}, total=False)

ModelSeatgeekEventsByCategoryResponseDoc = TypedDict('ModelSeatgeekEventsByCategoryResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSeatgeekEventsByCategoryResult],
    'msg': NotRequired[str],
}, total=False)

ModelSeatgeekEventsByCategoryResult = TypedDict('ModelSeatgeekEventsByCategoryResult', {
    'events': NotRequired[list[ModelSeatgeekEvent]],
    'extras': NotRequired[dict[str, Any]],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'taxonomy_id': NotRequired[int],
    'total': NotRequired[int],
}, total=False)

ModelSeatgeekEventResponseDoc = TypedDict('ModelSeatgeekEventResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSeatgeekEvent],
    'msg': NotRequired[str],
}, total=False)

ModelSeatgeekCitiesResponseDoc = TypedDict('ModelSeatgeekCitiesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSeatgeekCitiesResult],
    'msg': NotRequired[str],
}, total=False)

ModelSeatgeekCitiesResult = TypedDict('ModelSeatgeekCitiesResult', {
    'cities': NotRequired[list[ModelSeatgeekCity]],
    'total': NotRequired[int],
}, total=False)

ModelSeatgeekCity = TypedDict('ModelSeatgeekCity', {
    'country': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[int],
    'lat': NotRequired[float],
    'lon': NotRequired[float],
    'name': NotRequired[str],
    'radius': NotRequired[str],
    'show_concerts': NotRequired[bool],
    'show_sports': NotRequired[bool],
    'show_theater': NotRequired[bool],
    'slug': NotRequired[str],
    'state': NotRequired[str],
}, total=False)

ModelSeatgeekCategoriesResponseDoc = TypedDict('ModelSeatgeekCategoriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSeatgeekCategoriesResult],
    'msg': NotRequired[str],
}, total=False)

ModelSeatgeekCategoriesResult = TypedDict('ModelSeatgeekCategoriesResult', {
    'categories': NotRequired[list[ModelSeatgeekCategory]],
    'extras': NotRequired[dict[str, Any]],
    'total': NotRequired[int],
}, total=False)

ModelSeatgeekCategory = TypedDict('ModelSeatgeekCategory', {
    'event_count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[int],
    'image': NotRequired[str],
    'is_visible': NotRequired[bool],
    'name': NotRequired[str],
    'next_event_datetime_utc': NotRequired[str],
    'parent_id': NotRequired[int],
    'performer_count': NotRequired[int],
    'rank': NotRequired[int],
    'seo_event_type': NotRequired[str],
    'short_name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

SeatgeekCategoriesResponse = ModelSeatgeekCategoriesResponseDoc
SeatgeekCategoriesParams = TypedDict('SeatgeekCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

SeatgeekCitiesResponse = ModelSeatgeekCitiesResponseDoc
SeatgeekCitiesParams = TypedDict('SeatgeekCitiesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

SeatgeekEventResponse = ModelSeatgeekEventResponseDoc
SeatgeekEventParams = TypedDict('SeatgeekEventParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[int],
}, total=False)

SeatgeekEventsByCategoryResponse = ModelSeatgeekEventsByCategoryResponseDoc
SeatgeekEventsByCategoryParams = TypedDict('SeatgeekEventsByCategoryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'taxonomy_id': Required[int],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

SeatgeekEventsNearResponse = ModelSeatgeekEventsNearResponseDoc
SeatgeekEventsNearParams = TypedDict('SeatgeekEventsNearParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'lat': Required[float],
    'lon': Required[float],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

SeatgeekPerformerResponse = ModelSeatgeekPerformerResponseDoc
SeatgeekPerformerParams = TypedDict('SeatgeekPerformerParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[int],
}, total=False)

SeatgeekPerformerEventsResponse = ModelSeatgeekPerformerEventsResponseDoc
SeatgeekPerformerEventsParams = TypedDict('SeatgeekPerformerEventsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'performer_id': Required[int],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

SeatgeekPerformersResponse = ModelSeatgeekPerformersResponseDoc
SeatgeekPerformersParams = TypedDict('SeatgeekPerformersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': NotRequired[str],
    'taxonomy_id': NotRequired[int],
    'slug': NotRequired[str],
    'ids': NotRequired[str],
    'sort': NotRequired[Literal['score.desc', 'score.asc']],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

SeatgeekSearchResponse = ModelSeatgeekSearchResponseDoc
SeatgeekSearchParams = TypedDict('SeatgeekSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
    'limit': NotRequired[int],
}, total=False)

SeatgeekTrendingResponse = ModelSeatgeekTrendingResponseDoc
SeatgeekTrendingParams = TypedDict('SeatgeekTrendingParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'lat': Required[float],
    'lon': Required[float],
}, total=False)

SeatgeekVenueResponse = ModelSeatgeekVenueResponseDoc
SeatgeekVenueParams = TypedDict('SeatgeekVenueParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[int],
}, total=False)

SeatgeekVenueEventsResponse = ModelSeatgeekVenueEventsResponseDoc
SeatgeekVenueEventsParams = TypedDict('SeatgeekVenueEventsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'venue_id': Required[int],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

SeatgeekVenuesResponse = ModelSeatgeekVenuesResponseDoc
SeatgeekVenuesParams = TypedDict('SeatgeekVenuesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': NotRequired[str],
    'city': NotRequired[str],
    'state': NotRequired[str],
    'country': NotRequired[str],
    'postal_code': NotRequired[str],
    'lat': NotRequired[float],
    'lon': NotRequired[float],
    'range': NotRequired[str],
    'slug': NotRequired[str],
    'ids': NotRequired[str],
    'sort': NotRequired[Literal['score.desc', 'score.asc']],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

class SeatgeekGroup:
    @overload
    def categories(self, **params: Unpack[SeatgeekCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[SeatgeekCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[SeatgeekCategoriesDefaultParams]) -> SeatgeekCategoriesResponse: ...
    @overload
    def cities(self, **params: Unpack[SeatgeekCitiesStreamParams]) -> BinaryIO: ...
    @overload
    def cities(self, **params: Unpack[SeatgeekCitiesTextResponseParams]) -> str: ...
    @overload
    def cities(self, **params: Unpack[SeatgeekCitiesDefaultParams]) -> SeatgeekCitiesResponse: ...
    @overload
    def event(self, **params: Unpack[SeatgeekEventStreamParams]) -> BinaryIO: ...
    @overload
    def event(self, **params: Unpack[SeatgeekEventTextResponseParams]) -> str: ...
    @overload
    def event(self, **params: Unpack[SeatgeekEventDefaultParams]) -> SeatgeekEventResponse: ...
    @overload
    def events_by_category(self, **params: Unpack[SeatgeekEventsByCategoryStreamParams]) -> BinaryIO: ...
    @overload
    def events_by_category(self, **params: Unpack[SeatgeekEventsByCategoryTextResponseParams]) -> str: ...
    @overload
    def events_by_category(self, **params: Unpack[SeatgeekEventsByCategoryDefaultParams]) -> SeatgeekEventsByCategoryResponse: ...
    @overload
    def events_near(self, **params: Unpack[SeatgeekEventsNearStreamParams]) -> BinaryIO: ...
    @overload
    def events_near(self, **params: Unpack[SeatgeekEventsNearTextResponseParams]) -> str: ...
    @overload
    def events_near(self, **params: Unpack[SeatgeekEventsNearDefaultParams]) -> SeatgeekEventsNearResponse: ...
    @overload
    def performer(self, **params: Unpack[SeatgeekPerformerStreamParams]) -> BinaryIO: ...
    @overload
    def performer(self, **params: Unpack[SeatgeekPerformerTextResponseParams]) -> str: ...
    @overload
    def performer(self, **params: Unpack[SeatgeekPerformerDefaultParams]) -> SeatgeekPerformerResponse: ...
    @overload
    def performer_events(self, **params: Unpack[SeatgeekPerformerEventsStreamParams]) -> BinaryIO: ...
    @overload
    def performer_events(self, **params: Unpack[SeatgeekPerformerEventsTextResponseParams]) -> str: ...
    @overload
    def performer_events(self, **params: Unpack[SeatgeekPerformerEventsDefaultParams]) -> SeatgeekPerformerEventsResponse: ...
    @overload
    def performers(self, **params: Unpack[SeatgeekPerformersStreamParams]) -> BinaryIO: ...
    @overload
    def performers(self, **params: Unpack[SeatgeekPerformersTextResponseParams]) -> str: ...
    @overload
    def performers(self, **params: Unpack[SeatgeekPerformersDefaultParams]) -> SeatgeekPerformersResponse: ...
    @overload
    def search(self, **params: Unpack[SeatgeekSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[SeatgeekSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[SeatgeekSearchDefaultParams]) -> SeatgeekSearchResponse: ...
    @overload
    def trending(self, **params: Unpack[SeatgeekTrendingStreamParams]) -> BinaryIO: ...
    @overload
    def trending(self, **params: Unpack[SeatgeekTrendingTextResponseParams]) -> str: ...
    @overload
    def trending(self, **params: Unpack[SeatgeekTrendingDefaultParams]) -> SeatgeekTrendingResponse: ...
    @overload
    def venue(self, **params: Unpack[SeatgeekVenueStreamParams]) -> BinaryIO: ...
    @overload
    def venue(self, **params: Unpack[SeatgeekVenueTextResponseParams]) -> str: ...
    @overload
    def venue(self, **params: Unpack[SeatgeekVenueDefaultParams]) -> SeatgeekVenueResponse: ...
    @overload
    def venue_events(self, **params: Unpack[SeatgeekVenueEventsStreamParams]) -> BinaryIO: ...
    @overload
    def venue_events(self, **params: Unpack[SeatgeekVenueEventsTextResponseParams]) -> str: ...
    @overload
    def venue_events(self, **params: Unpack[SeatgeekVenueEventsDefaultParams]) -> SeatgeekVenueEventsResponse: ...
    @overload
    def venues(self, **params: Unpack[SeatgeekVenuesStreamParams]) -> BinaryIO: ...
    @overload
    def venues(self, **params: Unpack[SeatgeekVenuesTextResponseParams]) -> str: ...
    @overload
    def venues(self, **params: Unpack[SeatgeekVenuesDefaultParams]) -> SeatgeekVenuesResponse: ...

OperationId = Literal[
    'seatgeek-categories',
    'seatgeek-cities',
    'seatgeek-event',
    'seatgeek-events-by-category',
    'seatgeek-events-near',
    'seatgeek-performer',
    'seatgeek-performer-events',
    'seatgeek-performers',
    'seatgeek-search',
    'seatgeek-trending',
    'seatgeek-venue',
    'seatgeek-venue-events',
    'seatgeek-venues',
]

class CrawloraClient:
    seatgeek: SeatgeekGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['seatgeek-categories'],
        params: SeatgeekCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SeatgeekCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['seatgeek-cities'],
        params: SeatgeekCitiesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SeatgeekCitiesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['seatgeek-event'],
        params: SeatgeekEventParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SeatgeekEventResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['seatgeek-events-by-category'],
        params: SeatgeekEventsByCategoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SeatgeekEventsByCategoryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['seatgeek-events-near'],
        params: SeatgeekEventsNearParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SeatgeekEventsNearResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['seatgeek-performer'],
        params: SeatgeekPerformerParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SeatgeekPerformerResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['seatgeek-performer-events'],
        params: SeatgeekPerformerEventsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SeatgeekPerformerEventsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['seatgeek-performers'],
        params: SeatgeekPerformersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SeatgeekPerformersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['seatgeek-search'],
        params: SeatgeekSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SeatgeekSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['seatgeek-trending'],
        params: SeatgeekTrendingParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SeatgeekTrendingResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['seatgeek-venue'],
        params: SeatgeekVenueParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SeatgeekVenueResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['seatgeek-venue-events'],
        params: SeatgeekVenueEventsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SeatgeekVenueEventsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['seatgeek-venues'],
        params: SeatgeekVenuesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SeatgeekVenuesResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['seatgeek-categories'],
        params: SeatgeekCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SeatgeekCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['seatgeek-cities'],
        params: SeatgeekCitiesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SeatgeekCitiesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['seatgeek-event'],
        params: SeatgeekEventParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SeatgeekEventResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['seatgeek-events-by-category'],
        params: SeatgeekEventsByCategoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SeatgeekEventsByCategoryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['seatgeek-events-near'],
        params: SeatgeekEventsNearParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SeatgeekEventsNearResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['seatgeek-performer'],
        params: SeatgeekPerformerParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SeatgeekPerformerResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['seatgeek-performer-events'],
        params: SeatgeekPerformerEventsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SeatgeekPerformerEventsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['seatgeek-performers'],
        params: SeatgeekPerformersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SeatgeekPerformersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['seatgeek-search'],
        params: SeatgeekSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SeatgeekSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['seatgeek-trending'],
        params: SeatgeekTrendingParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SeatgeekTrendingResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['seatgeek-venue'],
        params: SeatgeekVenueParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SeatgeekVenueResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['seatgeek-venue-events'],
        params: SeatgeekVenueEventsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SeatgeekVenueEventsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['seatgeek-venues'],
        params: SeatgeekVenuesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SeatgeekVenuesResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class SeatGeekClient(CrawloraClient):
    def __enter__(self) -> SeatGeekClient: ...
    @overload
    def categories(self, **params: Unpack[SeatgeekCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[SeatgeekCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[SeatgeekCategoriesDefaultParams]) -> SeatgeekCategoriesResponse: ...
    @overload
    def cities(self, **params: Unpack[SeatgeekCitiesStreamParams]) -> BinaryIO: ...
    @overload
    def cities(self, **params: Unpack[SeatgeekCitiesTextResponseParams]) -> str: ...
    @overload
    def cities(self, **params: Unpack[SeatgeekCitiesDefaultParams]) -> SeatgeekCitiesResponse: ...
    @overload
    def event(self, **params: Unpack[SeatgeekEventStreamParams]) -> BinaryIO: ...
    @overload
    def event(self, **params: Unpack[SeatgeekEventTextResponseParams]) -> str: ...
    @overload
    def event(self, **params: Unpack[SeatgeekEventDefaultParams]) -> SeatgeekEventResponse: ...
    @overload
    def events_by_category(self, **params: Unpack[SeatgeekEventsByCategoryStreamParams]) -> BinaryIO: ...
    @overload
    def events_by_category(self, **params: Unpack[SeatgeekEventsByCategoryTextResponseParams]) -> str: ...
    @overload
    def events_by_category(self, **params: Unpack[SeatgeekEventsByCategoryDefaultParams]) -> SeatgeekEventsByCategoryResponse: ...
    @overload
    def events_near(self, **params: Unpack[SeatgeekEventsNearStreamParams]) -> BinaryIO: ...
    @overload
    def events_near(self, **params: Unpack[SeatgeekEventsNearTextResponseParams]) -> str: ...
    @overload
    def events_near(self, **params: Unpack[SeatgeekEventsNearDefaultParams]) -> SeatgeekEventsNearResponse: ...
    @overload
    def performer(self, **params: Unpack[SeatgeekPerformerStreamParams]) -> BinaryIO: ...
    @overload
    def performer(self, **params: Unpack[SeatgeekPerformerTextResponseParams]) -> str: ...
    @overload
    def performer(self, **params: Unpack[SeatgeekPerformerDefaultParams]) -> SeatgeekPerformerResponse: ...
    @overload
    def performer_events(self, **params: Unpack[SeatgeekPerformerEventsStreamParams]) -> BinaryIO: ...
    @overload
    def performer_events(self, **params: Unpack[SeatgeekPerformerEventsTextResponseParams]) -> str: ...
    @overload
    def performer_events(self, **params: Unpack[SeatgeekPerformerEventsDefaultParams]) -> SeatgeekPerformerEventsResponse: ...
    @overload
    def performers(self, **params: Unpack[SeatgeekPerformersStreamParams]) -> BinaryIO: ...
    @overload
    def performers(self, **params: Unpack[SeatgeekPerformersTextResponseParams]) -> str: ...
    @overload
    def performers(self, **params: Unpack[SeatgeekPerformersDefaultParams]) -> SeatgeekPerformersResponse: ...
    @overload
    def search(self, **params: Unpack[SeatgeekSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[SeatgeekSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[SeatgeekSearchDefaultParams]) -> SeatgeekSearchResponse: ...
    @overload
    def trending(self, **params: Unpack[SeatgeekTrendingStreamParams]) -> BinaryIO: ...
    @overload
    def trending(self, **params: Unpack[SeatgeekTrendingTextResponseParams]) -> str: ...
    @overload
    def trending(self, **params: Unpack[SeatgeekTrendingDefaultParams]) -> SeatgeekTrendingResponse: ...
    @overload
    def venue(self, **params: Unpack[SeatgeekVenueStreamParams]) -> BinaryIO: ...
    @overload
    def venue(self, **params: Unpack[SeatgeekVenueTextResponseParams]) -> str: ...
    @overload
    def venue(self, **params: Unpack[SeatgeekVenueDefaultParams]) -> SeatgeekVenueResponse: ...
    @overload
    def venue_events(self, **params: Unpack[SeatgeekVenueEventsStreamParams]) -> BinaryIO: ...
    @overload
    def venue_events(self, **params: Unpack[SeatgeekVenueEventsTextResponseParams]) -> str: ...
    @overload
    def venue_events(self, **params: Unpack[SeatgeekVenueEventsDefaultParams]) -> SeatgeekVenueEventsResponse: ...
    @overload
    def venues(self, **params: Unpack[SeatgeekVenuesStreamParams]) -> BinaryIO: ...
    @overload
    def venues(self, **params: Unpack[SeatgeekVenuesTextResponseParams]) -> str: ...
    @overload
    def venues(self, **params: Unpack[SeatgeekVenuesDefaultParams]) -> SeatgeekVenuesResponse: ...

class AsyncSeatGeekClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncSeatGeekClient: ...
    seatgeek: _AsyncSeatgeekGroup
    @overload
    async def categories(self, **params: Unpack[SeatgeekCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[SeatgeekCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[SeatgeekCategoriesDefaultParams]) -> SeatgeekCategoriesResponse: ...
    @overload
    async def cities(self, **params: Unpack[SeatgeekCitiesStreamParams]) -> BinaryIO: ...
    @overload
    async def cities(self, **params: Unpack[SeatgeekCitiesTextResponseParams]) -> str: ...
    @overload
    async def cities(self, **params: Unpack[SeatgeekCitiesDefaultParams]) -> SeatgeekCitiesResponse: ...
    @overload
    async def event(self, **params: Unpack[SeatgeekEventStreamParams]) -> BinaryIO: ...
    @overload
    async def event(self, **params: Unpack[SeatgeekEventTextResponseParams]) -> str: ...
    @overload
    async def event(self, **params: Unpack[SeatgeekEventDefaultParams]) -> SeatgeekEventResponse: ...
    @overload
    async def events_by_category(self, **params: Unpack[SeatgeekEventsByCategoryStreamParams]) -> BinaryIO: ...
    @overload
    async def events_by_category(self, **params: Unpack[SeatgeekEventsByCategoryTextResponseParams]) -> str: ...
    @overload
    async def events_by_category(self, **params: Unpack[SeatgeekEventsByCategoryDefaultParams]) -> SeatgeekEventsByCategoryResponse: ...
    @overload
    async def events_near(self, **params: Unpack[SeatgeekEventsNearStreamParams]) -> BinaryIO: ...
    @overload
    async def events_near(self, **params: Unpack[SeatgeekEventsNearTextResponseParams]) -> str: ...
    @overload
    async def events_near(self, **params: Unpack[SeatgeekEventsNearDefaultParams]) -> SeatgeekEventsNearResponse: ...
    @overload
    async def performer(self, **params: Unpack[SeatgeekPerformerStreamParams]) -> BinaryIO: ...
    @overload
    async def performer(self, **params: Unpack[SeatgeekPerformerTextResponseParams]) -> str: ...
    @overload
    async def performer(self, **params: Unpack[SeatgeekPerformerDefaultParams]) -> SeatgeekPerformerResponse: ...
    @overload
    async def performer_events(self, **params: Unpack[SeatgeekPerformerEventsStreamParams]) -> BinaryIO: ...
    @overload
    async def performer_events(self, **params: Unpack[SeatgeekPerformerEventsTextResponseParams]) -> str: ...
    @overload
    async def performer_events(self, **params: Unpack[SeatgeekPerformerEventsDefaultParams]) -> SeatgeekPerformerEventsResponse: ...
    @overload
    async def performers(self, **params: Unpack[SeatgeekPerformersStreamParams]) -> BinaryIO: ...
    @overload
    async def performers(self, **params: Unpack[SeatgeekPerformersTextResponseParams]) -> str: ...
    @overload
    async def performers(self, **params: Unpack[SeatgeekPerformersDefaultParams]) -> SeatgeekPerformersResponse: ...
    @overload
    async def search(self, **params: Unpack[SeatgeekSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[SeatgeekSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[SeatgeekSearchDefaultParams]) -> SeatgeekSearchResponse: ...
    @overload
    async def trending(self, **params: Unpack[SeatgeekTrendingStreamParams]) -> BinaryIO: ...
    @overload
    async def trending(self, **params: Unpack[SeatgeekTrendingTextResponseParams]) -> str: ...
    @overload
    async def trending(self, **params: Unpack[SeatgeekTrendingDefaultParams]) -> SeatgeekTrendingResponse: ...
    @overload
    async def venue(self, **params: Unpack[SeatgeekVenueStreamParams]) -> BinaryIO: ...
    @overload
    async def venue(self, **params: Unpack[SeatgeekVenueTextResponseParams]) -> str: ...
    @overload
    async def venue(self, **params: Unpack[SeatgeekVenueDefaultParams]) -> SeatgeekVenueResponse: ...
    @overload
    async def venue_events(self, **params: Unpack[SeatgeekVenueEventsStreamParams]) -> BinaryIO: ...
    @overload
    async def venue_events(self, **params: Unpack[SeatgeekVenueEventsTextResponseParams]) -> str: ...
    @overload
    async def venue_events(self, **params: Unpack[SeatgeekVenueEventsDefaultParams]) -> SeatgeekVenueEventsResponse: ...
    @overload
    async def venues(self, **params: Unpack[SeatgeekVenuesStreamParams]) -> BinaryIO: ...
    @overload
    async def venues(self, **params: Unpack[SeatgeekVenuesTextResponseParams]) -> str: ...
    @overload
    async def venues(self, **params: Unpack[SeatgeekVenuesDefaultParams]) -> SeatgeekVenuesResponse: ...

class _AsyncSeatgeekGroup:
    @overload
    async def categories(self, **params: Unpack[SeatgeekCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[SeatgeekCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[SeatgeekCategoriesDefaultParams]) -> SeatgeekCategoriesResponse: ...
    @overload
    async def cities(self, **params: Unpack[SeatgeekCitiesStreamParams]) -> BinaryIO: ...
    @overload
    async def cities(self, **params: Unpack[SeatgeekCitiesTextResponseParams]) -> str: ...
    @overload
    async def cities(self, **params: Unpack[SeatgeekCitiesDefaultParams]) -> SeatgeekCitiesResponse: ...
    @overload
    async def event(self, **params: Unpack[SeatgeekEventStreamParams]) -> BinaryIO: ...
    @overload
    async def event(self, **params: Unpack[SeatgeekEventTextResponseParams]) -> str: ...
    @overload
    async def event(self, **params: Unpack[SeatgeekEventDefaultParams]) -> SeatgeekEventResponse: ...
    @overload
    async def events_by_category(self, **params: Unpack[SeatgeekEventsByCategoryStreamParams]) -> BinaryIO: ...
    @overload
    async def events_by_category(self, **params: Unpack[SeatgeekEventsByCategoryTextResponseParams]) -> str: ...
    @overload
    async def events_by_category(self, **params: Unpack[SeatgeekEventsByCategoryDefaultParams]) -> SeatgeekEventsByCategoryResponse: ...
    @overload
    async def events_near(self, **params: Unpack[SeatgeekEventsNearStreamParams]) -> BinaryIO: ...
    @overload
    async def events_near(self, **params: Unpack[SeatgeekEventsNearTextResponseParams]) -> str: ...
    @overload
    async def events_near(self, **params: Unpack[SeatgeekEventsNearDefaultParams]) -> SeatgeekEventsNearResponse: ...
    @overload
    async def performer(self, **params: Unpack[SeatgeekPerformerStreamParams]) -> BinaryIO: ...
    @overload
    async def performer(self, **params: Unpack[SeatgeekPerformerTextResponseParams]) -> str: ...
    @overload
    async def performer(self, **params: Unpack[SeatgeekPerformerDefaultParams]) -> SeatgeekPerformerResponse: ...
    @overload
    async def performer_events(self, **params: Unpack[SeatgeekPerformerEventsStreamParams]) -> BinaryIO: ...
    @overload
    async def performer_events(self, **params: Unpack[SeatgeekPerformerEventsTextResponseParams]) -> str: ...
    @overload
    async def performer_events(self, **params: Unpack[SeatgeekPerformerEventsDefaultParams]) -> SeatgeekPerformerEventsResponse: ...
    @overload
    async def performers(self, **params: Unpack[SeatgeekPerformersStreamParams]) -> BinaryIO: ...
    @overload
    async def performers(self, **params: Unpack[SeatgeekPerformersTextResponseParams]) -> str: ...
    @overload
    async def performers(self, **params: Unpack[SeatgeekPerformersDefaultParams]) -> SeatgeekPerformersResponse: ...
    @overload
    async def search(self, **params: Unpack[SeatgeekSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[SeatgeekSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[SeatgeekSearchDefaultParams]) -> SeatgeekSearchResponse: ...
    @overload
    async def trending(self, **params: Unpack[SeatgeekTrendingStreamParams]) -> BinaryIO: ...
    @overload
    async def trending(self, **params: Unpack[SeatgeekTrendingTextResponseParams]) -> str: ...
    @overload
    async def trending(self, **params: Unpack[SeatgeekTrendingDefaultParams]) -> SeatgeekTrendingResponse: ...
    @overload
    async def venue(self, **params: Unpack[SeatgeekVenueStreamParams]) -> BinaryIO: ...
    @overload
    async def venue(self, **params: Unpack[SeatgeekVenueTextResponseParams]) -> str: ...
    @overload
    async def venue(self, **params: Unpack[SeatgeekVenueDefaultParams]) -> SeatgeekVenueResponse: ...
    @overload
    async def venue_events(self, **params: Unpack[SeatgeekVenueEventsStreamParams]) -> BinaryIO: ...
    @overload
    async def venue_events(self, **params: Unpack[SeatgeekVenueEventsTextResponseParams]) -> str: ...
    @overload
    async def venue_events(self, **params: Unpack[SeatgeekVenueEventsDefaultParams]) -> SeatgeekVenueEventsResponse: ...
    @overload
    async def venues(self, **params: Unpack[SeatgeekVenuesStreamParams]) -> BinaryIO: ...
    @overload
    async def venues(self, **params: Unpack[SeatgeekVenuesTextResponseParams]) -> str: ...
    @overload
    async def venues(self, **params: Unpack[SeatgeekVenuesDefaultParams]) -> SeatgeekVenuesResponse: ...

SeatgeekCategoriesDefaultParams = TypedDict('SeatgeekCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

SeatgeekCategoriesTextResponseParams = TypedDict('SeatgeekCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

SeatgeekCategoriesStreamParams = TypedDict('SeatgeekCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

SeatgeekCitiesDefaultParams = TypedDict('SeatgeekCitiesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

SeatgeekCitiesTextResponseParams = TypedDict('SeatgeekCitiesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

SeatgeekCitiesStreamParams = TypedDict('SeatgeekCitiesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

SeatgeekEventDefaultParams = TypedDict('SeatgeekEventDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[int],
}, total=False)

SeatgeekEventTextResponseParams = TypedDict('SeatgeekEventTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[int],
}, total=False)

SeatgeekEventStreamParams = TypedDict('SeatgeekEventStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[int],
}, total=False)

SeatgeekEventsByCategoryDefaultParams = TypedDict('SeatgeekEventsByCategoryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'taxonomy_id': Required[int],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

SeatgeekEventsByCategoryTextResponseParams = TypedDict('SeatgeekEventsByCategoryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'taxonomy_id': Required[int],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

SeatgeekEventsByCategoryStreamParams = TypedDict('SeatgeekEventsByCategoryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'taxonomy_id': Required[int],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

SeatgeekEventsNearDefaultParams = TypedDict('SeatgeekEventsNearDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'lat': Required[float],
    'lon': Required[float],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

SeatgeekEventsNearTextResponseParams = TypedDict('SeatgeekEventsNearTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'lat': Required[float],
    'lon': Required[float],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

SeatgeekEventsNearStreamParams = TypedDict('SeatgeekEventsNearStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'lat': Required[float],
    'lon': Required[float],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

SeatgeekPerformerDefaultParams = TypedDict('SeatgeekPerformerDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[int],
}, total=False)

SeatgeekPerformerTextResponseParams = TypedDict('SeatgeekPerformerTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[int],
}, total=False)

SeatgeekPerformerStreamParams = TypedDict('SeatgeekPerformerStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[int],
}, total=False)

SeatgeekPerformerEventsDefaultParams = TypedDict('SeatgeekPerformerEventsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'performer_id': Required[int],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

SeatgeekPerformerEventsTextResponseParams = TypedDict('SeatgeekPerformerEventsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'performer_id': Required[int],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

SeatgeekPerformerEventsStreamParams = TypedDict('SeatgeekPerformerEventsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'performer_id': Required[int],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

SeatgeekPerformersDefaultParams = TypedDict('SeatgeekPerformersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': NotRequired[str],
    'taxonomy_id': NotRequired[int],
    'slug': NotRequired[str],
    'ids': NotRequired[str],
    'sort': NotRequired[Literal['score.desc', 'score.asc']],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

SeatgeekPerformersTextResponseParams = TypedDict('SeatgeekPerformersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': NotRequired[str],
    'taxonomy_id': NotRequired[int],
    'slug': NotRequired[str],
    'ids': NotRequired[str],
    'sort': NotRequired[Literal['score.desc', 'score.asc']],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

SeatgeekPerformersStreamParams = TypedDict('SeatgeekPerformersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': NotRequired[str],
    'taxonomy_id': NotRequired[int],
    'slug': NotRequired[str],
    'ids': NotRequired[str],
    'sort': NotRequired[Literal['score.desc', 'score.asc']],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

SeatgeekSearchDefaultParams = TypedDict('SeatgeekSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
    'limit': NotRequired[int],
}, total=False)

SeatgeekSearchTextResponseParams = TypedDict('SeatgeekSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
    'limit': NotRequired[int],
}, total=False)

SeatgeekSearchStreamParams = TypedDict('SeatgeekSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
    'limit': NotRequired[int],
}, total=False)

SeatgeekTrendingDefaultParams = TypedDict('SeatgeekTrendingDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'lat': Required[float],
    'lon': Required[float],
}, total=False)

SeatgeekTrendingTextResponseParams = TypedDict('SeatgeekTrendingTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'lat': Required[float],
    'lon': Required[float],
}, total=False)

SeatgeekTrendingStreamParams = TypedDict('SeatgeekTrendingStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'lat': Required[float],
    'lon': Required[float],
}, total=False)

SeatgeekVenueDefaultParams = TypedDict('SeatgeekVenueDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[int],
}, total=False)

SeatgeekVenueTextResponseParams = TypedDict('SeatgeekVenueTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[int],
}, total=False)

SeatgeekVenueStreamParams = TypedDict('SeatgeekVenueStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[int],
}, total=False)

SeatgeekVenueEventsDefaultParams = TypedDict('SeatgeekVenueEventsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'venue_id': Required[int],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

SeatgeekVenueEventsTextResponseParams = TypedDict('SeatgeekVenueEventsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'venue_id': Required[int],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

SeatgeekVenueEventsStreamParams = TypedDict('SeatgeekVenueEventsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'venue_id': Required[int],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

SeatgeekVenuesDefaultParams = TypedDict('SeatgeekVenuesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': NotRequired[str],
    'city': NotRequired[str],
    'state': NotRequired[str],
    'country': NotRequired[str],
    'postal_code': NotRequired[str],
    'lat': NotRequired[float],
    'lon': NotRequired[float],
    'range': NotRequired[str],
    'slug': NotRequired[str],
    'ids': NotRequired[str],
    'sort': NotRequired[Literal['score.desc', 'score.asc']],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

SeatgeekVenuesTextResponseParams = TypedDict('SeatgeekVenuesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': NotRequired[str],
    'city': NotRequired[str],
    'state': NotRequired[str],
    'country': NotRequired[str],
    'postal_code': NotRequired[str],
    'lat': NotRequired[float],
    'lon': NotRequired[float],
    'range': NotRequired[str],
    'slug': NotRequired[str],
    'ids': NotRequired[str],
    'sort': NotRequired[Literal['score.desc', 'score.asc']],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

SeatgeekVenuesStreamParams = TypedDict('SeatgeekVenuesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': NotRequired[str],
    'city': NotRequired[str],
    'state': NotRequired[str],
    'country': NotRequired[str],
    'postal_code': NotRequired[str],
    'lat': NotRequired[float],
    'lon': NotRequired[float],
    'range': NotRequired[str],
    'slug': NotRequired[str],
    'ids': NotRequired[str],
    'sort': NotRequired[Literal['score.desc', 'score.asc']],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)
