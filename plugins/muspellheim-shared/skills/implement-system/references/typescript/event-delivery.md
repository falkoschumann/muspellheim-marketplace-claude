# TypeScript: Event Delivery

- [Direct Calls](#direct-calls)
- [Listeners](#listeners)
- [Rejected Commands](#rejected-commands)

The application layer delivers new events to policies, event handlers and
process managers after they are appended. Use the simplest variant that is
sufficient:

1. Direct calls for a few receivers.
2. Listeners when a service would have to know too many receivers or receivers
   of other bounded contexts.
3. [Event consumers](event-consumer.md) when events must not get lost or a
   process manager has timers.

The first two variants deliver `at-most-once`: after a crash or an error, an
event is not delivered again. When the model demands `at-least-once`, ask me
whether to use event consumers or to change the model.

The events are already stored when they are delivered. An error of a receiver
must therefore neither fail the command nor stop the other receivers.

## Direct Calls

Example, which extends the `OrderService` from [Command](command.md):

```typescript
accepted: async (newEvents): Promise<CommandStatus> => {
  // append events
  await this.#deliver(newEvents);
  return success();
},
```

```typescript
async #deliver(events: readonly OrderEvent[]) {
  for (const event of events) {
    try {
      await this.#refundHandler.handle(event);
    } catch (error) {
      console.error(error);
    }
  }
}
```

## Listeners

The service gets the publisher injected and calls `publish(newEvents)` instead
of `#deliver(newEvents)`. Wait for the listeners, so that tests need no waiting
and the order of the events is kept.

```typescript
export type Listener<E extends Event> = (event: E) => Promise<void>;

export class EventPublisher<E extends Event> {
  #listeners: Listener<E>[] = [];
  #onError;

  constructor(onError: (error: unknown) => void) {
    this.#onError = onError;
  }

  subscribe(listener: Listener<E>) {
    this.#listeners.push(listener);
  }

  async publish(events: readonly E[]) {
    for (const event of events) {
      for (const listener of this.#listeners) {
        try {
          await listener(event);
        } catch (error) {
          this.#onError(error);
        }
      }
    }
  }
}
```

Example for a [policy](policy.md) and an [event handler](event-handler.md) in
`main.ts`:

```typescript
const publisher = new EventPublisher<OrderEvent>(console.error);
const dispatch = createDispatch(handleCommand, (command, errorMessage) =>
  console.warn(`Rejected ${command.type}: ${errorMessage}`),
);
const refundHandler = new RefundHandler(paymentGateway);

publisher.subscribe((event) => dispatch(react(event)));
publisher.subscribe((event) => refundHandler.handle(event));
```

## Rejected Commands

The rejection of an emitted command is a decision of the domain that a retry
does not change. Report it and continue. When the domain must react to it,
propose an event for it in the model.

```typescript
export type Dispatch<C> = (commands: readonly C[]) => Promise<void>;

export function createDispatch<C>(
  handle: (command: C) => Promise<CommandStatus>,
  onRejected: (command: C, errorMessage: string) => void,
): Dispatch<C> {
  return async (commands) => {
    for (const command of commands) {
      const status = await handle(command);
      if (!isSuccess(status)) {
        onRejected(command, status.errorMessage);
      }
    }
  };
}
```
