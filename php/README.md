# Crawlora SeatGeek API client for PHP (`crawlora/seatgeek`)

This PHP package calls Crawlora's hosted SeatGeek API at `https://api.crawlora.net/api/v1`. It exposes 13 endpoints covering event search, performers, venues, taxonomies, and nearby event listings. It does not call or scrape SeatGeek directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=seatgeek-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=seatgeek-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=seatgeek-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=seatgeek-php-pricing)

## Install

```sh
composer require crawlora/seatgeek
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=seatgeek-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=seatgeek-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Seatgeek\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("seatgeek-search", ['q' => 'basketball', 'limit' => 3]);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 13 API operations.

## Supported SeatGeek API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-seatgeek/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=seatgeek-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=seatgeek-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-seatgeek). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-seatgeek/blob/main/docs/usage.md).
