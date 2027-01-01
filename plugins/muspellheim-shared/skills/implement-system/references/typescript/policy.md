# TypeScript: Policy

A policy is a pure function without state that maps one event to commands. When
the reaction depends on earlier events, it is a process manager.

Example:

```typescript
type OrderPolicyCommand =
  | { type: "reserve-stock"; data: { orderId: string } }
  | { type: "review-order"; data: { orderId: string } };

function react(event: OrderEvent): readonly OrderPolicyCommand[] {
  switch (event.type) {
    case "order-placed": {
      const { orderId, items } = event.data;
      // constraint: only-large-orders-are-reviewed
      return items.length > 100
        ? [
            { type: "reserve-stock", data: { orderId } },
            { type: "review-order", data: { orderId } },
          ]
        : [{ type: "reserve-stock", data: { orderId } }];
    }
    case "order-cancelled":
      return [];
  }
}
```

The application [delivers the events](event-delivery.md) and dispatches the
commands. With `at-least-once` delivery the same commands can be emitted again.
When the model names `self` as owner of the idempotency, let `decide` of the
receiving command accept the repetition without events.

ESDM has no scenarios for policies. Write one test per handled event and name
the tests of a constraint after it, with the boundary values on both sides:

```typescript
test("only-large-orders-are-reviewed: 100 items", () => {
  const event = createOrderPlaced({ orderId: "4711", itemCount: 100 });

  const commands = react(event);

  expect(commands).toEqual([
    { type: "reserve-stock", data: { orderId: "4711" } },
  ]);
});
```
