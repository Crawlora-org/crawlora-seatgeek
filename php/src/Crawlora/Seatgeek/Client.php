<?php

declare(strict_types=1);

namespace Crawlora\Seatgeek;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'seatgeek';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 13;
    public const OPERATION_IDS = ["seatgeek-categories", "seatgeek-cities", "seatgeek-event", "seatgeek-events-by-category", "seatgeek-events-near", "seatgeek-performer", "seatgeek-performer-events", "seatgeek-performers", "seatgeek-search", "seatgeek-trending", "seatgeek-venue", "seatgeek-venue-events", "seatgeek-venues"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"seatgeek-categories": {"bodyParam": null, "bodyRequired": false, "id": "seatgeek-categories", "method": "GET", "params": [], "path": "/seatgeek/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "seatgeek-cities": {"bodyParam": null, "bodyRequired": false, "id": "seatgeek-cities", "method": "GET", "params": [], "path": "/seatgeek/cities", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "seatgeek-event": {"bodyParam": null, "bodyRequired": false, "id": "seatgeek-event", "method": "GET", "params": [{"description": "SeatGeek's own numeric event id", "in": "query", "name": "id", "required": true, "type": "integer", "x-example": 17695775}], "path": "/seatgeek/event", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "seatgeek-events-by-category": {"bodyParam": null, "bodyRequired": false, "id": "seatgeek-events-by-category", "method": "GET", "params": [{"description": "A SeatGeek taxonomy id from GET /seatgeek/categories", "in": "query", "name": "taxonomy_id", "required": true, "type": "integer", "x-example": 1010100}, {"default": 1, "description": "1-based page number", "in": "query", "name": "page", "type": "integer"}, {"default": 25, "description": "Results per page, 1-50", "in": "query", "name": "per_page", "type": "integer"}], "path": "/seatgeek/events-by-category", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "taxonomy_id", "required": true, "type": "integer"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "seatgeek-events-near": {"bodyParam": null, "bodyRequired": false, "id": "seatgeek-events-near", "method": "GET", "params": [{"description": "Latitude", "in": "query", "name": "lat", "required": true, "type": "number", "x-example": 35.08794}, {"description": "Longitude", "in": "query", "name": "lon", "required": true, "type": "number", "x-example": -106.6357}, {"default": 1, "description": "1-based page number", "in": "query", "name": "page", "type": "integer"}, {"default": 25, "description": "Results per page, 1-50", "in": "query", "name": "per_page", "type": "integer"}], "path": "/seatgeek/events-near", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "lat", "required": true, "type": "number"}, {"in": "query", "name": "lon", "required": true, "type": "number"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "seatgeek-performer": {"bodyParam": null, "bodyRequired": false, "id": "seatgeek-performer", "method": "GET", "params": [{"description": "SeatGeek's own numeric performer id", "in": "query", "name": "id", "required": true, "type": "integer", "x-example": 1}], "path": "/seatgeek/performer", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "seatgeek-performer-events": {"bodyParam": null, "bodyRequired": false, "id": "seatgeek-performer-events", "method": "GET", "params": [{"description": "SeatGeek's own numeric performer id", "in": "query", "name": "performer_id", "required": true, "type": "integer", "x-example": 1}, {"default": 1, "description": "1-based page number", "in": "query", "name": "page", "type": "integer"}, {"default": 25, "description": "Results per page, 1-50", "in": "query", "name": "per_page", "type": "integer"}], "path": "/seatgeek/performer-events", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "performer_id", "required": true, "type": "integer"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "seatgeek-performers": {"bodyParam": null, "bodyRequired": false, "id": "seatgeek-performers", "method": "GET", "params": [{"description": "Name search", "in": "query", "name": "q", "type": "string", "x-example": "yankees"}, {"description": "Category id from seatgeek-categories", "in": "query", "name": "taxonomy_id", "type": "integer", "x-example": 1010100}, {"description": "Exact performer slug", "in": "query", "name": "slug", "type": "string", "x-example": "new-york-yankees"}, {"description": "Comma-separated performer ids, up to 25", "in": "query", "name": "ids", "type": "string", "x-example": "1,2"}, {"description": "Sort", "enum": ["score.desc", "score.asc"], "in": "query", "name": "sort", "type": "string"}, {"default": 1, "description": "1-based page number", "in": "query", "name": "page", "type": "integer"}, {"default": 25, "description": "Results per page, 1-50", "in": "query", "name": "per_page", "type": "integer"}], "path": "/seatgeek/performers", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"in": "query", "name": "taxonomy_id", "type": "integer"}, {"in": "query", "name": "slug", "type": "string"}, {"in": "query", "name": "ids", "type": "string"}, {"enum": ["score.desc", "score.asc"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "seatgeek-search": {"bodyParam": null, "bodyRequired": false, "id": "seatgeek-search", "method": "GET", "params": [{"description": "Free-text search query", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "dodgers"}, {"default": 10, "description": "Maximum results per result type (events/performers/venues), 1-50", "in": "query", "name": "limit", "type": "integer"}], "path": "/seatgeek/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "seatgeek-trending": {"bodyParam": null, "bodyRequired": false, "id": "seatgeek-trending", "method": "GET", "params": [{"description": "Latitude", "in": "query", "name": "lat", "required": true, "type": "number", "x-example": 40.7128}, {"description": "Longitude", "in": "query", "name": "lon", "required": true, "type": "number", "x-example": -74.006}], "path": "/seatgeek/trending", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "lat", "required": true, "type": "number"}, {"in": "query", "name": "lon", "required": true, "type": "number"}], "security": ["ApiKeyAuth"]}, "seatgeek-venue": {"bodyParam": null, "bodyRequired": false, "id": "seatgeek-venue", "method": "GET", "params": [{"description": "SeatGeek's own numeric venue id", "in": "query", "name": "id", "required": true, "type": "integer", "x-example": 1}], "path": "/seatgeek/venue", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "seatgeek-venue-events": {"bodyParam": null, "bodyRequired": false, "id": "seatgeek-venue-events", "method": "GET", "params": [{"description": "SeatGeek's own numeric venue id", "in": "query", "name": "venue_id", "required": true, "type": "integer", "x-example": 1}, {"default": 1, "description": "1-based page number", "in": "query", "name": "page", "type": "integer"}, {"default": 25, "description": "Results per page, 1-50", "in": "query", "name": "per_page", "type": "integer"}], "path": "/seatgeek/venue-events", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "venue_id", "required": true, "type": "integer"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "seatgeek-venues": {"bodyParam": null, "bodyRequired": false, "id": "seatgeek-venues", "method": "GET", "params": [{"description": "Name search", "in": "query", "name": "q", "type": "string", "x-example": "target"}, {"description": "City name", "in": "query", "name": "city", "type": "string", "x-example": "Minneapolis"}, {"description": "Two-letter state or province code", "in": "query", "name": "state", "type": "string", "x-example": "MN"}, {"description": "Two-letter country code", "in": "query", "name": "country", "type": "string", "x-example": "US"}, {"description": "Postal code", "in": "query", "name": "postal_code", "type": "string", "x-example": "55403"}, {"description": "Latitude; requires lon and range", "in": "query", "name": "lat", "type": "number", "x-example": 44.98}, {"description": "Longitude; requires lat and range", "in": "query", "name": "lon", "type": "number", "x-example": -93.27}, {"description": "Radius, a number followed by mi or km", "in": "query", "name": "range", "type": "string", "x-example": "10mi"}, {"description": "Exact venue slug", "in": "query", "name": "slug", "type": "string", "x-example": "target-field"}, {"description": "Comma-separated venue ids, up to 25", "in": "query", "name": "ids", "type": "string", "x-example": "1,10"}, {"description": "Sort", "enum": ["score.desc", "score.asc"], "in": "query", "name": "sort", "type": "string"}, {"default": 1, "description": "1-based page number", "in": "query", "name": "page", "type": "integer"}, {"default": 25, "description": "Results per page, 1-50", "in": "query", "name": "per_page", "type": "integer"}], "path": "/seatgeek/venues", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"in": "query", "name": "city", "type": "string"}, {"in": "query", "name": "state", "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "postal_code", "type": "string"}, {"in": "query", "name": "lat", "type": "number"}, {"in": "query", "name": "lon", "type": "number"}, {"in": "query", "name": "range", "type": "string"}, {"in": "query", "name": "slug", "type": "string"}, {"in": "query", "name": "ids", "type": "string"}, {"enum": ["score.desc", "score.asc"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-seatgeek-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("seatgeek-categories", $params, $responseType);
    }
    public function cities(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("seatgeek-cities", $params, $responseType);
    }
    public function event(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("seatgeek-event", $params, $responseType);
    }
    public function events_by_category(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("seatgeek-events-by-category", $params, $responseType);
    }
    public function events_near(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("seatgeek-events-near", $params, $responseType);
    }
    public function performer(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("seatgeek-performer", $params, $responseType);
    }
    public function performer_events(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("seatgeek-performer-events", $params, $responseType);
    }
    public function performers(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("seatgeek-performers", $params, $responseType);
    }
    public function search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("seatgeek-search", $params, $responseType);
    }
    public function trending(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("seatgeek-trending", $params, $responseType);
    }
    public function venue(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("seatgeek-venue", $params, $responseType);
    }
    public function venue_events(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("seatgeek-venue-events", $params, $responseType);
    }
    public function venues(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("seatgeek-venues", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
