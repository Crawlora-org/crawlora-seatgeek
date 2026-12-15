"""Typed SeatGeek client for the Crawlora hosted API."""

from .platform import SeatGeekClient, AsyncSeatGeekClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = SeatGeekClient
AsyncClient = AsyncSeatGeekClient
__version__ = '0.1.0'
DISPLAY_NAME = 'SeatGeek'
PLATFORM = 'seatgeek'
CONTRACT_REVISION = 'sha256:393c19d54f480bd59760d03c462463f655c604cd61022164df595ecd0ec24cd7'

__all__ = [
    "SeatGeekClient", "AsyncSeatGeekClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
