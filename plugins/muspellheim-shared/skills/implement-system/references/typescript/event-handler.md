# TypeScript: Event Handler

An event handler has no state, causes side effects outside the domain and never
issues commands. It gets the infrastructure for its side effects injected as
[Nullables](nullables.md).

Example:

```typescript
class RefundHandler {
  #paymentGateway;

  constructor(paymentGateway: PaymentGateway) {
    this.#paymentGateway = paymentGateway;
  }

  async handle(event: OrderEvent): Promise<void> {
    switch (event.type) {
      case "order-cancelled":
        await this.#paymentGateway.refund({
          orderId: event.data.orderId,
          idempotencyKey: `refund:${event.data.orderId}`,
        });
        break;
      case "order-placed":
        break;
    }
  }
}
```

Let errors of the infrastructure pass through. The
[event delivery](event-delivery.md) reports them or delivers the event again.

Implement the idempotency as the model defines its owner:

- `downstream`: pass a key derived from the event, never a random one.
- `self`: remember the position of handled events and skip them.
- `infrastructure`, `not-required`: nothing to do in the handler.

ESDM has no scenarios for event handlers. Write one test per side effect and one
per constraint that prevents it, and check the tracked output:

```typescript
test("refunds payment when order is cancelled", async () => {
  const paymentGateway = PaymentGateway.createNull();
  const refunds = paymentGateway.trackRefunds();
  const handler = new RefundHandler(paymentGateway);

  await handler.handle({
    type: "order-cancelled",
    data: { orderId: "4711", reason: "changed mind" },
    tags: ["orderId:4711"],
  });

  expect(refunds.data).toEqual([
    { orderId: "4711", idempotencyKey: "refund:4711" },
  ]);
});
```
