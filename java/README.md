# Crawlora SeatGeek API client for Java

The official Java client for Crawlora's hosted SeatGeek API. It exposes 13 endpoints covering event search, performers, venues, taxonomies, and nearby event listings. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=seatgeek-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=seatgeek-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=seatgeek-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=seatgeek-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-seatgeek</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=seatgeek-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=seatgeek-java-console) to get an API key.

```java
import net.crawlora.seatgeek.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.search(Map.ofEntries(Map.entry("q", "basketball"), Map.entry("limit", 3)));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported SeatGeek API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-seatgeek/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=seatgeek-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-seatgeek)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=seatgeek-java-api-docs)
