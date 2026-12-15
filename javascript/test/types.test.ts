import { SeatGeekClient } from "../src/index.js";

const client = new SeatGeekClient({ apiKey: "test-key" });
void client.event({"id": 1});
void client.request("seatgeek-event", {"id": 1});
const streamResponse: Promise<Response> = client.request("seatgeek-event", {"id": 1}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("seatgeek-event", {"id": 1}, { responseType: "stream" });
const directStream: Promise<Response> = client.event({"id": 1}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("seatgeek-event", {"id": 1}, { responseType: "text" });
const rawText: Promise<string> = client.request("seatgeek-event", {"id": 1}, { responseType: "text" });
void rawText;


void client.categories();
void client.request("seatgeek-categories");
// @ts-expect-error The selected operation requires its documented params.
void client.event();
