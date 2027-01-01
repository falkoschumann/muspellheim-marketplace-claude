# TypeScript: Event Consumer

- [Event Consumer](#event-consumer)
- [Composition](#composition)
- [Tests](#tests)

Use event consumers instead of the simple [event delivery](event-delivery.md)
only when it is not sufficient. Every policy, event handler and process manager
then has its own consumer. It reads new events from the
[event store](event-store.md) in order and remembers the position of the last
one as its checkpoint. A failing consumer does not stop the others.

## Event Consumer

The `deliveryGuarantee` in the model decides when the checkpoint is saved.

```typescript
// Implement it as Nullable, if possible in the database of the event store
export interface CheckpointStore {
  load(consumer: string): Promise<SequencePosition | undefined>;
  save(consumer: string, position: SequencePosition): Promise<void>;
}

export type EventConsumerOptions<E extends Event> = Readonly<{
  name: string;
  query: Query;
  deliveryGuarantee: "at-least-once" | "at-most-once";
  handle: (event: SequencedEvent<E>) => Promise<void>;
}>;

export class EventConsumer<E extends Event> {
  #eventStore;
  #checkpointStore;
  #options;

  constructor(
    eventStore: EventStore,
    checkpointStore: CheckpointStore,
    options: EventConsumerOptions<E>,
  ) {
    this.#eventStore = eventStore;
    this.#checkpointStore = checkpointStore;
    this.#options = options;
  }

  async run(): Promise<void> {
    const { name, query, deliveryGuarantee, handle } = this.#options;
    const after = await this.#checkpointStore.load(name);
    const events = await this.#eventStore.read<E>(query, { after });
    for (const event of events) {
      if (deliveryGuarantee === "at-most-once") {
        await this.#checkpointStore.save(name, event.position);
      }
      await handle(event);
      if (deliveryGuarantee === "at-least-once") {
        await this.#checkpointStore.save(name, event.position);
      }
    }
  }
}
```

- The name identifies the checkpoint. Renaming a consumer delivers all events
  again.
- Without a checkpoint, a consumer starts with the first event. When you add one
  to a system with existing events, ask me whether it should handle the past or
  start at the current position.
- An error passes through. With `at-least-once` the event is delivered again and
  blocks later events of this consumer until it succeeds, so errors must be
  visible in operation.

## Composition

Polling works with every event store and continues after a restart. Runs of the
same consumer must not overlap, so start the next one only after the last one
has ended, and run each consumer in only one process.

```typescript
export function startPolling(
  run: () => Promise<void>,
  onError: (error: unknown) => void,
  interval = 1000,
): () => void {
  let isStopped = false;
  let timeout: ReturnType<typeof setTimeout> | undefined;

  async function poll() {
    try {
      await run();
    } catch (error) {
      onError(error);
    }
    if (!isStopped) {
      timeout = setTimeout(poll, interval);
    }
  }

  void poll();
  return () => {
    isStopped = true;
    clearTimeout(timeout);
  };
}
```

Example for a [policy](policy.md) and an [event handler](event-handler.md) in
`main.ts`, with `createDispatch` from [Event Delivery](event-delivery.md):

```typescript
const dispatch = createDispatch(handleCommand, (command, errorMessage) =>
  console.warn(`Rejected ${command.type}: ${errorMessage}`),
);
const orderPolicy = new EventConsumer<OrderEvent>(eventStore, checkpointStore, {
  name: "order-policy",
  query: Query.fromItems({ types: ["order-placed"] }),
  deliveryGuarantee: "at-least-once",
  handle: ({ event }) => dispatch(react(event)),
});

const refundHandler = new RefundHandler(paymentGateway);
const refunds = new EventConsumer<OrderEvent>(eventStore, checkpointStore, {
  name: "refund-handler",
  query: Query.fromItems({ types: ["order-cancelled"] }),
  deliveryGuarantee: "at-least-once",
  handle: ({ event }) => refundHandler.handle(event),
});

for (const consumer of [orderPolicy, refunds]) {
  startPolling(() => consumer.run(), console.error);
}
```

## Tests

Call `run()` directly, never wait for polling. Test the consumer once with
`createNull()` of both stores, not again for every policy or handler:

- A second run does not deliver the same events again.
- After an error, `at-least-once` delivers the event again and `at-most-once`
  does not.
