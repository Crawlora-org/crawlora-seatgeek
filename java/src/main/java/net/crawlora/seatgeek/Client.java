package net.crawlora.seatgeek;

import net.crawlora.Json;

import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.TreeSet;

/** Client for the SeatGeek endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 13;
    public static final List<String> OPERATION_IDS = List.of(
            "seatgeek-categories",
            "seatgeek-cities",
            "seatgeek-event",
            "seatgeek-events-by-category",
            "seatgeek-events-near",
            "seatgeek-performer",
            "seatgeek-performer-events",
            "seatgeek-performers",
            "seatgeek-search",
            "seatgeek-trending",
            "seatgeek-venue",
            "seatgeek-venue-events",
            "seatgeek-venues"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("seatgeek-categories", new Operation("seatgeek-categories", "GET", "/seatgeek/categories", Map.of(), List.of("application/json")));
        operations.put("seatgeek-cities", new Operation("seatgeek-cities", "GET", "/seatgeek/cities", Map.of(), List.of("application/json")));
        operations.put("seatgeek-event", new Operation("seatgeek-event", "GET", "/seatgeek/event", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("seatgeek-events-by-category", new Operation("seatgeek-events-by-category", "GET", "/seatgeek/events-by-category", Map.ofEntries(Map.entry("taxonomy_id", new Param("taxonomy_id", "query", true, "integer", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("per_page", new Param("per_page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("seatgeek-events-near", new Operation("seatgeek-events-near", "GET", "/seatgeek/events-near", Map.ofEntries(Map.entry("lat", new Param("lat", "query", true, "number", List.of(), "csv")), Map.entry("lon", new Param("lon", "query", true, "number", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("per_page", new Param("per_page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("seatgeek-performer", new Operation("seatgeek-performer", "GET", "/seatgeek/performer", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("seatgeek-performer-events", new Operation("seatgeek-performer-events", "GET", "/seatgeek/performer-events", Map.ofEntries(Map.entry("performer_id", new Param("performer_id", "query", true, "integer", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("per_page", new Param("per_page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("seatgeek-performers", new Operation("seatgeek-performers", "GET", "/seatgeek/performers", Map.ofEntries(Map.entry("q", new Param("q", "query", false, "string", List.of(), "csv")), Map.entry("taxonomy_id", new Param("taxonomy_id", "query", false, "integer", List.of(), "csv")), Map.entry("slug", new Param("slug", "query", false, "string", List.of(), "csv")), Map.entry("ids", new Param("ids", "query", false, "string", List.of(), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("score.desc", "score.asc"), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("per_page", new Param("per_page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("seatgeek-search", new Operation("seatgeek-search", "GET", "/seatgeek/search", Map.ofEntries(Map.entry("q", new Param("q", "query", true, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("seatgeek-trending", new Operation("seatgeek-trending", "GET", "/seatgeek/trending", Map.ofEntries(Map.entry("lat", new Param("lat", "query", true, "number", List.of(), "csv")), Map.entry("lon", new Param("lon", "query", true, "number", List.of(), "csv"))), List.of("application/json")));
        operations.put("seatgeek-venue", new Operation("seatgeek-venue", "GET", "/seatgeek/venue", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("seatgeek-venue-events", new Operation("seatgeek-venue-events", "GET", "/seatgeek/venue-events", Map.ofEntries(Map.entry("venue_id", new Param("venue_id", "query", true, "integer", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("per_page", new Param("per_page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("seatgeek-venues", new Operation("seatgeek-venues", "GET", "/seatgeek/venues", Map.ofEntries(Map.entry("q", new Param("q", "query", false, "string", List.of(), "csv")), Map.entry("city", new Param("city", "query", false, "string", List.of(), "csv")), Map.entry("state", new Param("state", "query", false, "string", List.of(), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of(), "csv")), Map.entry("postal_code", new Param("postal_code", "query", false, "string", List.of(), "csv")), Map.entry("lat", new Param("lat", "query", false, "number", List.of(), "csv")), Map.entry("lon", new Param("lon", "query", false, "number", List.of(), "csv")), Map.entry("range", new Param("range", "query", false, "string", List.of(), "csv")), Map.entry("slug", new Param("slug", "query", false, "string", List.of(), "csv")), Map.entry("ids", new Param("ids", "query", false, "string", List.of(), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("score.desc", "score.asc"), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("per_page", new Param("per_page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        OPERATIONS = Collections.unmodifiableMap(operations);
    }

    private final String apiKey;
    private final String baseUrl;
    private final Duration timeout;
    private final HttpClient http;
    private volatile boolean closed;

    /** Create a client using Crawlora's hosted API and the default 30 second timeout. */
    public Client(String apiKey) {
        this(apiKey, DEFAULT_BASE_URL, Duration.ofSeconds(30));
    }

    /** Create a client with an explicit hosted API base URL and request timeout. */
    public Client(String apiKey, String baseUrl, Duration timeout) {
        if (apiKey == null || apiKey.isBlank()) throw new IllegalArgumentException("apiKey is required");
        if (baseUrl == null || baseUrl.isBlank()) throw new IllegalArgumentException("baseUrl is required");
        this.apiKey = apiKey;
        this.baseUrl = baseUrl.replaceAll("/+$", "");
        this.timeout = Objects.requireNonNull(timeout, "timeout");
        if (timeout.isZero() || timeout.isNegative()) throw new IllegalArgumentException("timeout must be positive");
        this.http = HttpClient.newBuilder().connectTimeout(timeout).build();
    }

    public String getBaseUrl() { return baseUrl; }
    public Duration getTimeout() { return timeout; }
    public int getOperationCount() { return OPERATION_COUNT; }
    public List<String> getOperationIds() { return OPERATION_IDS; }
    public static Map<String, Operation> operations() { return OPERATIONS; }

    /** Dispatch a selected operation by id. Parameters use the exact OpenAPI names. */
    public Object request(String operationId, Map<String, ?> params) {
        if (closed) throw new IllegalStateException("client is closed");
        Operation operation = OPERATIONS.get(operationId);
        if (operation == null) throw new IllegalArgumentException("unknown SeatGeek operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        boolean hasBodyParam = !operation.bodyParam().isEmpty();
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (hasBodyParam) {
            unknown.remove("body");
            unknown.remove(operation.bodyParam());
        }
        if (!unknown.isEmpty()) throw new IllegalArgumentException("unknown parameters for " + operationId + ": " + unknown);

        String path = operation.path();
        List<Map.Entry<String, String>> query = new ArrayList<>();
        for (Param param : operation.params().values()) {
            Object value = values.get(param.name());
            if (value == null) {
                if (param.required()) throw new IllegalArgumentException("missing required parameter: " + param.name());
                continue;
            }
            validateEnum(param, value);
            if (param.location().equals("path")) {
                path = path.replace("{" + param.name() + "}", pathEncode(value.toString()));
            } else {
                addQuery(query, param, value);
            }
        }
        if (path.matches(".*\\{[^}]+}.*")) throw new IllegalArgumentException("missing path parameter for " + operationId);
        StringBuilder url = new StringBuilder(baseUrl).append(path);
        for (int i = 0; i < query.size(); i++) {
            url.append(i == 0 ? '?' : '&').append(queryEncode(query.get(i).getKey()))
                    .append('=').append(queryEncode(query.get(i).getValue()));
        }
        HttpRequest.Builder builder = HttpRequest.newBuilder(URI.create(url.toString()))
                .timeout(timeout)
                .header("x-api-key", apiKey)
                .header("Accept", acceptHeader(operation));
        if (hasBodyParam) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
        } else if (post) {
            builder.POST(HttpRequest.BodyPublishers.noBody());
        } else {
            builder.GET();
        }
        HttpRequest request = builder.build();
        try {
            HttpResponse<String> response = http.send(request, HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
            String body = response.body();
            String contentType = response.headers().firstValue("content-type").orElse("").toLowerCase();
            Object parsed = body;
            if (contentType.contains("application/json") && !body.isEmpty()) {
                try { parsed = Json.parse(body); }
                catch (RuntimeException error) { throw new CrawloraException("Crawlora returned invalid JSON", error); }
            }
            if (response.statusCode() < 200 || response.statusCode() >= 300) {
                String message = "Crawlora request failed with HTTP " + response.statusCode();
                if (parsed instanceof Map<?, ?> map && map.get("msg") != null) message = map.get("msg").toString();
                throw new CrawloraException(message, response.statusCode(), parsed);
            }
            return parsed;
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new CrawloraException("Crawlora request interrupted", error);
        } catch (IOException error) {
            throw new CrawloraException("Crawlora network request failed", error);
        }
    }

    public Object categories(Map<String, ?> params) { return request("seatgeek-categories", params); }
    public Object cities(Map<String, ?> params) { return request("seatgeek-cities", params); }
    public Object event(Map<String, ?> params) { return request("seatgeek-event", params); }
    public Object eventsByCategory(Map<String, ?> params) { return request("seatgeek-events-by-category", params); }
    public Object eventsNear(Map<String, ?> params) { return request("seatgeek-events-near", params); }
    public Object performer(Map<String, ?> params) { return request("seatgeek-performer", params); }
    public Object performerEvents(Map<String, ?> params) { return request("seatgeek-performer-events", params); }
    public Object performers(Map<String, ?> params) { return request("seatgeek-performers", params); }
    public Object search(Map<String, ?> params) { return request("seatgeek-search", params); }
    public Object trending(Map<String, ?> params) { return request("seatgeek-trending", params); }
    public Object venue(Map<String, ?> params) { return request("seatgeek-venue", params); }
    public Object venueEvents(Map<String, ?> params) { return request("seatgeek-venue-events", params); }
    public Object venues(Map<String, ?> params) { return request("seatgeek-venues", params); }

    private static String acceptHeader(Operation operation) {
        return operation.produces().isEmpty() ? "application/json" : String.join(", ", operation.produces());
    }

    private static void validateEnum(Param param, Object value) {
        if (param.enumValues().isEmpty()) return;
        for (Object item : items(value)) {
            if (!param.enumValues().contains(String.valueOf(item))) {
                throw new IllegalArgumentException("invalid " + param.name() + ": expected one of " + param.enumValues());
            }
        }
    }

    private static void addQuery(List<Map.Entry<String, String>> query, Param param, Object value) {
        List<?> values = items(value);
        String delimiter = switch (param.collectionFormat()) {
            case "ssv" -> " ";
            case "tsv" -> "\t";
            case "pipes" -> "|";
            default -> ",";
        };
        if (value instanceof Iterable<?> || value.getClass().isArray()) {
            String joined = String.join(delimiter, values.stream().map(String::valueOf).toList());
            query.add(Map.entry(param.name(), joined));
        } else {
            query.add(Map.entry(param.name(), String.valueOf(value)));
        }
    }

    private static List<?> items(Object value) {
        if (value instanceof Iterable<?> iterable) {
            List<Object> result = new ArrayList<>();
            iterable.forEach(result::add);
            return result;
        }
        if (value != null && value.getClass().isArray()) {
            int length = java.lang.reflect.Array.getLength(value);
            List<Object> result = new ArrayList<>(length);
            for (int i = 0; i < length; i++) result.add(java.lang.reflect.Array.get(value, i));
            return result;
        }
        return List.of(value);
    }

    private static String pathEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8).replace("+", "%20");
    }

    private static String queryEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8);
    }

    @Override public void close() { closed = true; }
}
