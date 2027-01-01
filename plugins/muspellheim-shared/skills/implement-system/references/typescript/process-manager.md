# TypeScript: Process Manager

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
