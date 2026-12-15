import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class SeatGeekClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  categories(params?: OperationParamsMap["seatgeek-categories"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  cities(params?: OperationParamsMap["seatgeek-cities"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  event(params: OperationParamsMap["seatgeek-event"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  eventsByCategory(params: OperationParamsMap["seatgeek-events-by-category"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  eventsNear(params: OperationParamsMap["seatgeek-events-near"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  performer(params: OperationParamsMap["seatgeek-performer"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  performerEvents(params: OperationParamsMap["seatgeek-performer-events"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  performers(params?: OperationParamsMap["seatgeek-performers"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  search(params: OperationParamsMap["seatgeek-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  trending(params: OperationParamsMap["seatgeek-trending"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  venue(params: OperationParamsMap["seatgeek-venue"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  venueEvents(params: OperationParamsMap["seatgeek-venue-events"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  venues(params?: OperationParamsMap["seatgeek-venues"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  categories(params?: OperationParamsMap["seatgeek-categories"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  cities(params?: OperationParamsMap["seatgeek-cities"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  event(params: OperationParamsMap["seatgeek-event"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  eventsByCategory(params: OperationParamsMap["seatgeek-events-by-category"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  eventsNear(params: OperationParamsMap["seatgeek-events-near"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  performer(params: OperationParamsMap["seatgeek-performer"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  performerEvents(params: OperationParamsMap["seatgeek-performer-events"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  performers(params?: OperationParamsMap["seatgeek-performers"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  search(params: OperationParamsMap["seatgeek-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  trending(params: OperationParamsMap["seatgeek-trending"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  venue(params: OperationParamsMap["seatgeek-venue"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  venueEvents(params: OperationParamsMap["seatgeek-venue-events"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  venues(params?: OperationParamsMap["seatgeek-venues"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  categories(...args: OperationRequestArgs<"seatgeek-categories">): Promise<OperationResponseMap["seatgeek-categories"]>;
  cities(...args: OperationRequestArgs<"seatgeek-cities">): Promise<OperationResponseMap["seatgeek-cities"]>;
  event(...args: OperationRequestArgs<"seatgeek-event">): Promise<OperationResponseMap["seatgeek-event"]>;
  eventsByCategory(...args: OperationRequestArgs<"seatgeek-events-by-category">): Promise<OperationResponseMap["seatgeek-events-by-category"]>;
  eventsNear(...args: OperationRequestArgs<"seatgeek-events-near">): Promise<OperationResponseMap["seatgeek-events-near"]>;
  performer(...args: OperationRequestArgs<"seatgeek-performer">): Promise<OperationResponseMap["seatgeek-performer"]>;
  performerEvents(...args: OperationRequestArgs<"seatgeek-performer-events">): Promise<OperationResponseMap["seatgeek-performer-events"]>;
  performers(...args: OperationRequestArgs<"seatgeek-performers">): Promise<OperationResponseMap["seatgeek-performers"]>;
  search(...args: OperationRequestArgs<"seatgeek-search">): Promise<OperationResponseMap["seatgeek-search"]>;
  trending(...args: OperationRequestArgs<"seatgeek-trending">): Promise<OperationResponseMap["seatgeek-trending"]>;
  venue(...args: OperationRequestArgs<"seatgeek-venue">): Promise<OperationResponseMap["seatgeek-venue"]>;
  venueEvents(...args: OperationRequestArgs<"seatgeek-venue-events">): Promise<OperationResponseMap["seatgeek-venue-events"]>;
  venues(...args: OperationRequestArgs<"seatgeek-venues">): Promise<OperationResponseMap["seatgeek-venues"]>;
}
export { SeatGeekClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default SeatGeekClient;
