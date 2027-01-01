# TypeScript: Read Model and Query

Example:

```typescript
type OrderReadModel = Readonly<{
  orders: readonly Readonly<{
    orderId: string;
    status: "placed" | "cancelled";
  }>[];
}>;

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
