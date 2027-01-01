# TypeScript: Query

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

type GetOpenOrderQuery = object;
type GetOpenOrderResult = Readonly<{ orders: readonly { orderId: string }[] }>;

function getOpenOrders(
  readModel: OrderReadModel,
  query: GetOpenOrderQuery,
): GetOpenOrderResult {
  const orders = readModel.orders
    .filter((order) => order.status === "placed")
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

## UI

An empty result is a success, not an error.

Example:

```typescript
class OpenOrdersController {
  #service;

  constructor(service: OrderService) {
    this.#service = service;
  }

  async handle() {
    const result = await this.#service.getOpenOrders({});
    return { status: 200, body: result };
  }
}
```
