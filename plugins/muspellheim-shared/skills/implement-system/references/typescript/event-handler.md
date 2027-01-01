# TypeScript: Event Handler

An event handler has no state, causes side effects outside the domain and never
issues commands. It gets the infrastructure for its side effects injected.

Example:

```typescript
interface PaymentGateway {
  refund(refund: { orderId: string; idempotencyKey: string }): Promise<void>;
}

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

Let errors of the infrastructure pass through, so that the caller can deliver
the event again with `at-least-once`.

Implement the idempotency as the model defines its owner:

- `downstream`: pass a key derived from the event, never a random one.
- `self`: remember the position of handled events and skip them.
- `infrastructure`, `not-required`: nothing to do in the handler.

ESDM has no scenarios for event handlers. Write one test per side effect and one
per constraint that prevents it, and check the calls that reach the
infrastructure:

```typescript
test("refunds payment when order is cancelled", async () => {
  const refunds: object[] = [];
  const handler = new RefundHandler({
    refund: async (refund) => void refunds.push(refund),
  });

  await handler.handle({
    type: "order-cancelled",
    data: { orderId: "4711", reason: "changed mind" },
    tags: ["orderId:4711"],
  });

  expect(refunds).toEqual([{ orderId: "4711", idempotencyKey: "refund:4711" }]);
});
```
