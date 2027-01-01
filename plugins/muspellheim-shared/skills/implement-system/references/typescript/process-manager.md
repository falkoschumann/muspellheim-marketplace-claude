# TypeScript: Process Manager

- [State and Reaction](#state-and-reaction)
- [Application](#application)

## State and Reaction

Timers have the type "timer" and a timer name. Define timers as discriminated
union.

```typescript
type Timer<T extends string = string> = Readonly<{ type: "timer"; timer: T }>;

type Trigger<E extends Event, T extends Timer> = E | T;

type Reaction<C = Command, T extends string = string> = Readonly<{
  commands: readonly C[];
  setTimers: readonly T[];
  cancelTimers: readonly T[];
}>;
```

Example:

```typescript
type OrderProcessState = object;

const initialState: OrderProcessState = {};

type OrderTimer = Readonly<
  | { type: "timer"; timer: "time-to-ship" }
  | { type: "timer"; timer: "time-to-bill" }
>;

function react(
  state: OrderProcessState,
  trigger: Trigger<OrderEvent, OrderTimer>,
): Reaction<OrderCommand, OrderTimer["timer"]> {
  switch (trigger.type) {
    case "order-placed":
    case "order-cancelled":
    case "timer":
      // determine reaction
      return { commands: [], setTimers: [], cancelTimers: [] };
  }
}

function evolve(
  state: OrderProcessState,
  trigger: Trigger<OrderEvent, OrderTimer>,
): OrderProcessState {
  switch (trigger.type) {
    case "order-placed":
    case "order-cancelled":
    case "timer":
      // determine new state
      return state;
  }
}

function isEnded(state: OrderProcessState): boolean {
  // determine if process is ended
  return false;
}
```

## Application

This variant is sufficient without timers. Otherwise use the
[process manager with timers](process-manager-timers.md).

```typescript
// Implement it as Nullable
export interface ProcessStore<S> {
  load(id: string): Promise<S | undefined>;
  save(id: string, state: S): Promise<void>;
}
```

Save the state before dispatching the commands, because they can cause events
that change the same instance. Keep ended instances, so that late events do not
start them again.

Example, with `Dispatch` from [Event Delivery](event-delivery.md):

```typescript
class OrderProcess {
  #store;
  #dispatch;

  constructor(
    store: ProcessStore<OrderProcessState>,
    dispatch: Dispatch<OrderCommand>,
  ) {
    this.#store = store;
    this.#dispatch = dispatch;
  }

  async handle(event: OrderEvent) {
    const id = event.data.orderId; // correlatedBy
    let state = await this.#store.load(id);
    // startsWhen
    if (!state && event.type === "order-placed") {
      state = initialState;
    }
    if (!state || isEnded(state)) return;

    const { commands } = react(state, event);
    await this.#store.save(id, evolve(state, event));
    await this.#dispatch(commands);
  }
}
```

Test `react`, `evolve` and `isEnded` with the scenarios. Test the class only for
correlation and start.
