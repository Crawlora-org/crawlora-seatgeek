import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class SeatGeekClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-seatgeek-js/0.1.0" });
    this["categories"] = (...args) => this.request("seatgeek-categories", ...args);
    this["cities"] = (...args) => this.request("seatgeek-cities", ...args);
    this["event"] = (...args) => this.request("seatgeek-event", ...args);
    this["eventsByCategory"] = (...args) => this.request("seatgeek-events-by-category", ...args);
    this["eventsNear"] = (...args) => this.request("seatgeek-events-near", ...args);
    this["performer"] = (...args) => this.request("seatgeek-performer", ...args);
    this["performerEvents"] = (...args) => this.request("seatgeek-performer-events", ...args);
    this["performers"] = (...args) => this.request("seatgeek-performers", ...args);
    this["search"] = (...args) => this.request("seatgeek-search", ...args);
    this["trending"] = (...args) => this.request("seatgeek-trending", ...args);
    this["venue"] = (...args) => this.request("seatgeek-venue", ...args);
    this["venueEvents"] = (...args) => this.request("seatgeek-venue-events", ...args);
    this["venues"] = (...args) => this.request("seatgeek-venues", ...args);
  }
}

export { SeatGeekClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default SeatGeekClient;
