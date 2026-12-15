require "json"
require "net/http"
require "uri"

module Crawlora
  module Seatgeek
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"seatgeek-categories": {"bodyParam": null, "bodyRequired": false, "id": "seatgeek-categories", "method": "GET", "params": [], "path": "/seatgeek/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "seatgeek-cities": {"bodyParam": null, "bodyRequired": false, "id": "seatgeek-cities", "method": "GET", "params": [], "path": "/seatgeek/cities", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "seatgeek-event": {"bodyParam": null, "bodyRequired": false, "id": "seatgeek-event", "method": "GET", "params": [{"description": "SeatGeek's own numeric event id", "in": "query", "name": "id", "required": true, "type": "integer", "x-example": 17695775}], "path": "/seatgeek/event", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "seatgeek-events-by-category": {"bodyParam": null, "bodyRequired": false, "id": "seatgeek-events-by-category", "method": "GET", "params": [{"description": "A SeatGeek taxonomy id from GET /seatgeek/categories", "in": "query", "name": "taxonomy_id", "required": true, "type": "integer", "x-example": 1010100}, {"default": 1, "description": "1-based page number", "in": "query", "name": "page", "type": "integer"}, {"default": 25, "description": "Results per page, 1-50", "in": "query", "name": "per_page", "type": "integer"}], "path": "/seatgeek/events-by-category", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "taxonomy_id", "required": true, "type": "integer"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "seatgeek-events-near": {"bodyParam": null, "bodyRequired": false, "id": "seatgeek-events-near", "method": "GET", "params": [{"description": "Latitude", "in": "query", "name": "lat", "required": true, "type": "number", "x-example": 35.08794}, {"description": "Longitude", "in": "query", "name": "lon", "required": true, "type": "number", "x-example": -106.6357}, {"default": 1, "description": "1-based page number", "in": "query", "name": "page", "type": "integer"}, {"default": 25, "description": "Results per page, 1-50", "in": "query", "name": "per_page", "type": "integer"}], "path": "/seatgeek/events-near", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "lat", "required": true, "type": "number"}, {"in": "query", "name": "lon", "required": true, "type": "number"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "seatgeek-performer": {"bodyParam": null, "bodyRequired": false, "id": "seatgeek-performer", "method": "GET", "params": [{"description": "SeatGeek's own numeric performer id", "in": "query", "name": "id", "required": true, "type": "integer", "x-example": 1}], "path": "/seatgeek/performer", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "seatgeek-performer-events": {"bodyParam": null, "bodyRequired": false, "id": "seatgeek-performer-events", "method": "GET", "params": [{"description": "SeatGeek's own numeric performer id", "in": "query", "name": "performer_id", "required": true, "type": "integer", "x-example": 1}, {"default": 1, "description": "1-based page number", "in": "query", "name": "page", "type": "integer"}, {"default": 25, "description": "Results per page, 1-50", "in": "query", "name": "per_page", "type": "integer"}], "path": "/seatgeek/performer-events", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "performer_id", "required": true, "type": "integer"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "seatgeek-performers": {"bodyParam": null, "bodyRequired": false, "id": "seatgeek-performers", "method": "GET", "params": [{"description": "Name search", "in": "query", "name": "q", "type": "string", "x-example": "yankees"}, {"description": "Category id from seatgeek-categories", "in": "query", "name": "taxonomy_id", "type": "integer", "x-example": 1010100}, {"description": "Exact performer slug", "in": "query", "name": "slug", "type": "string", "x-example": "new-york-yankees"}, {"description": "Comma-separated performer ids, up to 25", "in": "query", "name": "ids", "type": "string", "x-example": "1,2"}, {"description": "Sort", "enum": ["score.desc", "score.asc"], "in": "query", "name": "sort", "type": "string"}, {"default": 1, "description": "1-based page number", "in": "query", "name": "page", "type": "integer"}, {"default": 25, "description": "Results per page, 1-50", "in": "query", "name": "per_page", "type": "integer"}], "path": "/seatgeek/performers", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"in": "query", "name": "taxonomy_id", "type": "integer"}, {"in": "query", "name": "slug", "type": "string"}, {"in": "query", "name": "ids", "type": "string"}, {"enum": ["score.desc", "score.asc"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "seatgeek-search": {"bodyParam": null, "bodyRequired": false, "id": "seatgeek-search", "method": "GET", "params": [{"description": "Free-text search query", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "dodgers"}, {"default": 10, "description": "Maximum results per result type (events/performers/venues), 1-50", "in": "query", "name": "limit", "type": "integer"}], "path": "/seatgeek/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "seatgeek-trending": {"bodyParam": null, "bodyRequired": false, "id": "seatgeek-trending", "method": "GET", "params": [{"description": "Latitude", "in": "query", "name": "lat", "required": true, "type": "number", "x-example": 40.7128}, {"description": "Longitude", "in": "query", "name": "lon", "required": true, "type": "number", "x-example": -74.006}], "path": "/seatgeek/trending", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "lat", "required": true, "type": "number"}, {"in": "query", "name": "lon", "required": true, "type": "number"}], "security": ["ApiKeyAuth"]}, "seatgeek-venue": {"bodyParam": null, "bodyRequired": false, "id": "seatgeek-venue", "method": "GET", "params": [{"description": "SeatGeek's own numeric venue id", "in": "query", "name": "id", "required": true, "type": "integer", "x-example": 1}], "path": "/seatgeek/venue", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "seatgeek-venue-events": {"bodyParam": null, "bodyRequired": false, "id": "seatgeek-venue-events", "method": "GET", "params": [{"description": "SeatGeek's own numeric venue id", "in": "query", "name": "venue_id", "required": true, "type": "integer", "x-example": 1}, {"default": 1, "description": "1-based page number", "in": "query", "name": "page", "type": "integer"}, {"default": 25, "description": "Results per page, 1-50", "in": "query", "name": "per_page", "type": "integer"}], "path": "/seatgeek/venue-events", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "venue_id", "required": true, "type": "integer"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "seatgeek-venues": {"bodyParam": null, "bodyRequired": false, "id": "seatgeek-venues", "method": "GET", "params": [{"description": "Name search", "in": "query", "name": "q", "type": "string", "x-example": "target"}, {"description": "City name", "in": "query", "name": "city", "type": "string", "x-example": "Minneapolis"}, {"description": "Two-letter state or province code", "in": "query", "name": "state", "type": "string", "x-example": "MN"}, {"description": "Two-letter country code", "in": "query", "name": "country", "type": "string", "x-example": "US"}, {"description": "Postal code", "in": "query", "name": "postal_code", "type": "string", "x-example": "55403"}, {"description": "Latitude; requires lon and range", "in": "query", "name": "lat", "type": "number", "x-example": 44.98}, {"description": "Longitude; requires lat and range", "in": "query", "name": "lon", "type": "number", "x-example": -93.27}, {"description": "Radius, a number followed by mi or km", "in": "query", "name": "range", "type": "string", "x-example": "10mi"}, {"description": "Exact venue slug", "in": "query", "name": "slug", "type": "string", "x-example": "target-field"}, {"description": "Comma-separated venue ids, up to 25", "in": "query", "name": "ids", "type": "string", "x-example": "1,10"}, {"description": "Sort", "enum": ["score.desc", "score.asc"], "in": "query", "name": "sort", "type": "string"}, {"default": 1, "description": "1-based page number", "in": "query", "name": "page", "type": "integer"}, {"default": 25, "description": "Results per page, 1-50", "in": "query", "name": "per_page", "type": "integer"}], "path": "/seatgeek/venues", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"in": "query", "name": "city", "type": "string"}, {"in": "query", "name": "state", "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "postal_code", "type": "string"}, {"in": "query", "name": "lat", "type": "number"}, {"in": "query", "name": "lon", "type": "number"}, {"in": "query", "name": "range", "type": "string"}, {"in": "query", "name": "slug", "type": "string"}, {"in": "query", "name": "ids", "type": "string"}, {"enum": ["score.desc", "score.asc"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["seatgeek-categories", "seatgeek-cities", "seatgeek-event", "seatgeek-events-by-category", "seatgeek-events-near", "seatgeek-performer", "seatgeek-performer-events", "seatgeek-performers", "seatgeek-search", "seatgeek-trending", "seatgeek-venue", "seatgeek-venue-events", "seatgeek-venues"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-seatgeek-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('seatgeek-categories', params, response_type: response_type)
      end
      define_method('cities') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('seatgeek-cities', params, response_type: response_type)
      end
      define_method('event') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('seatgeek-event', params, response_type: response_type)
      end
      define_method('events_by_category') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('seatgeek-events-by-category', params, response_type: response_type)
      end
      define_method('events_near') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('seatgeek-events-near', params, response_type: response_type)
      end
      define_method('performer') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('seatgeek-performer', params, response_type: response_type)
      end
      define_method('performer_events') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('seatgeek-performer-events', params, response_type: response_type)
      end
      define_method('performers') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('seatgeek-performers', params, response_type: response_type)
      end
      define_method('search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('seatgeek-search', params, response_type: response_type)
      end
      define_method('trending') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('seatgeek-trending', params, response_type: response_type)
      end
      define_method('venue') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('seatgeek-venue', params, response_type: response_type)
      end
      define_method('venue_events') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('seatgeek-venue-events', params, response_type: response_type)
      end
      define_method('venues') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('seatgeek-venues', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
