# TypeScript: Query

- [Read Model and Query](#read-model-and-query)
- [Application](#application)
- [UI](#ui)

## Read Model and Query

Example:

```typescript
type OrderReadModel = Readonly<{
  orders: readonly Readonly<{
    orderId: string;
    status: "placed" | "cancelled";
  }>[];
}>;

const initialReadModel: OrderReadModel = { orders: [] };

function project(readModel: OrderReadModel, event: OrderEvent): OrderReadModel {
  switch (event.type) {
    case "order-placed":
      return {
        orders: [
          ...readModel.orders,
          { orderId: event.data.orderId, status: "placed" },
        ],
      };
    case "order-cancelled":
      return {
        orders: readModel.orders.map((order) =>
          order.orderId === event.data.orderId
            ? { orderId: event.data.orderId, status: "cancelled" }
            : order,
        ),
      };
  }
}

type GetOpenOrderQuery = Readonly<{ limit?: number }>;
type GetOpenOrderResult = Readonly<{ orders: readonly { orderId: string }[] }>;

function getOpenOrders(
  readModel: OrderReadModel,
  query: GetOpenOrderQuery,
): GetOpenOrderResult {
  const orders = readModel.orders
    .filter((order) => order.status === "placed")
    .slice(0, query.limit)
    .map((order) => ({ orderId: order.orderId }));
  return { orders };
}
```

## Application

A query handler returns the result directly, without a status like a command. It
reads exactly the event types that `project` handles and never appends events.

Example:

```typescript
class OrderService {
  #store;

  constructor(store: EventStore) {
    this.#store = store;
  }

  async getOpenOrders(query: GetOpenOrderQuery): Promise<GetOpenOrderResult> {
    // Alternatively the store loads the read model
    const eventQuery = Query.fromItems({
      types: ["order-placed", "order-cancelled"],
    });
    const events = await this.#store.read<OrderEvent>(eventQuery);
    const readModel = events
      .map((e) => e.event)
      .reduce(project, initialReadModel);

    return getOpenOrders(readModel, query);
  }
}
```

Parse DTOs before they reach the service. Parameters from a URL are strings.

```typescript
function parseGetOpenOrderQuery(dto: unknown): GetOpenOrderQuery {
  const { limit } = parseObject(dto, "Query");
  if (limit === undefined) return {};

  const value = Number(limit);
  if (!Number.isInteger(value) || value < 1) {
    throw new TypeError("Limit is not a positive integer");
  }

  return { limit: value };
}
```

## UI

An empty result is a success, not an error. Catch errors only around parsing.

Example:

```typescript
class OpenOrdersController {
  #service;

  constructor(service: OrderService) {
    this.#service = service;
  }

  async handle(request: { query: unknown }) {
    let query: GetOpenOrderQuery;
    try {
      query = parseGetOpenOrderQuery(request.query);
    } catch (error) {
      return { status: 400, body: (error as TypeError).message };
    }

    const result = await this.#service.getOpenOrders(query);
    return { status: 200, body: result };
  }
}
```
