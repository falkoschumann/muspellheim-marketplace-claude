# TypeScript: Command

- [Aggregate and DCB](#aggregate-and-dcb)
- [Application](#application)
- [UI](#ui)

## Aggregate and DCB

Do not throw an error when an invariant is violated, instead return a rejection.

```typescript
export type Accepted<E> = Readonly<{ kind: "accepted"; events: readonly E[] }>;
export type Rejected<R> = Readonly<{ kind: "rejected"; rejection: R }>;
export type Decision<E, R> = Accepted<E> | Rejected<R>;

export function accept<E>(...events: E[]): Decision<E, never> {
  return { kind: "accepted", events };
}

export function reject<R>(rejection: R): Decision<never, R> {
  return { kind: "rejected", rejection };
}

export function isAccepted<E, R>(
  decision: Decision<E, R>,
): decision is Accepted<E> {
  return decision.kind === "accepted";
}

export function match<E, R, T>(
  decision: Decision<E, R>,
  handlers: {
    accepted: (events: readonly E[]) => T;
    rejected: (rejection: R) => T;
  },
): T {
  return isAccepted(decision)
    ? handlers.accepted(decision.events)
    : handlers.rejected(decision.rejection);
}
```

Optional a decider can be useful for Given-When-Then tests.

```typescript
export type Decider<C, S, E, R> = {
  initialState: S;
  decide: (state: S, command: C) => Decision<E, R>;
  evolve: (state: S, event: E) => S;
};
```

Example:

```typescript
type OrderState =
  | { status: "none" }
  | { status: "placed"; orderId: string }
  | { status: "shipped"; orderId: string }
  | { status: "cancelled"; orderId: string };

export const initialState: OrderState = { status: "none" };

function decide(
  state: OrderState,
  command: OrderCommand,
): Decision<OrderEvent, OrderRejection> {
  switch (command.type) {
    case "place-order":
      if (state.status !== "none")
        return reject({
          invariant: "order-already-exists",
          orderId: command.data.orderId,
        });
      if (command.data.items.length === 0)
        return reject({ invariant: "empty-order" });
      return accept({
        type: "order-placed",
        data: { orderId: command.data.orderId, items: command.data.items },
        tags: [`orderId:${command.data.orderId}`],
      });
    case "cancel-order":
      switch (state.status) {
        case "none":
          return reject({
            invariant: "order-not-found",
            orderId: command.data.orderId,
          });
        case "shipped":
          return reject({
            invariant: "order-already-shipped",
            orderId: command.data.orderId,
          });
        case "cancelled":
          // idempotent: no events, and also no rejection
          return accept();
        case "placed":
          return accept({
            type: "order-cancelled",
            data: {
              orderId: command.data.orderId,
              reason: command.data.reason,
            },
            tags: [`orderId:${command.data.orderId}`],
          });
      }
  }
}

function evolve(state: OrderState, event: OrderEvent): OrderState {
  switch (event.type) {
    case "order-placed":
      return { status: "placed", orderId: event.data.orderId };
    case "order-cancelled":
      return { status: "cancelled", orderId: event.data.orderId };
  }
}

// DCB only
function consults(): string[] {
  return ["order-placed", "order-cancelled"];
}
```

## Application

```typescript
export type Success<P = void> = Readonly<{
  kind: "success";
  payload: P;
}>;
export type Failure<E = string> = Readonly<{
  kind: "failure";
  errorMessage: E;
}>;
export type CommandStatus<P = void, M = string> = Success<P> | Failure<M>;

export function success(): Success;
export function success<P>(payload: P): Success<P>;
export function success(payload?: unknown): Success<unknown> {
  return { kind: "success", payload };
}

export function failure<E = string>(errorMessage: E): CommandStatus<never, E> {
  return { kind: "failure", errorMessage };
}

export function isSuccess<P, E>(
  status: CommandStatus<P, E>,
): status is Success<P> {
  return status.kind === "success";
}
```

Example:

```typescript
class OrderService {
  #store;

  constructor(store: EventStore) {
    this.#store = store;
  }

  async handle(command: OrderCommand): Promise<CommandStatus> {
    // Alternatively the store load and save the state
    const eventQuery = Query.fromItems({
      tags: [`orderId:${command.data.orderId}`],
    });
    const events = await this.#store.read<OrderEvent>(eventQuery);
    const state = events.map((e) => e.event).reduce(evolve, initialState);

    return match(decide(state, command), {
      accepted: async (newEvents): Promise<CommandStatus> => {
        if (newEvents.length > 0)
          await this.#store.append<OrderEvent>(newEvents, {
            failIfEventsMatch: eventQuery,
            after: events.at(-1)?.position,
          });
        return success();
      },
      rejected: async (r) => failure(r.invariant),
    });
  }
}
```

Parse DTOs before they reach the service. Check only the schema and the value
objects, copy only known properties and leave the invariants of the command to
`decide`, e.g. `empty-order`.

```typescript
function parseOrderCommand(dto: unknown): OrderCommand {
  const { type, data } = parseObject(dto, "Command");
  const { orderId, items, reason } = parseObject(data, "Data");
  switch (type) {
    case "place-order":
      if (!Array.isArray(items)) {
        throw new TypeError("Items is not an array");
      }
      return {
        type,
        data: {
          orderId: parseString(orderId, "Order ID"),
          items: items.map((item) => parseObject(item, "Item")),
        },
      };
    case "cancel-order":
      return {
        type,
        data: {
          orderId: parseString(orderId, "Order ID"),
          reason: parseString(reason, "Reason"),
        },
      };
    default:
      throw new TypeError("Command type is unknown");
  }
}
```

## UI

Catch errors only around parsing, so that a `TypeError` caused by a bug is not
reported as invalid input.

Example:

```typescript
class OrderController {
  #service;

  constructor(service: OrderService) {
    this.#service = service;
  }

  async handle(request: { body: unknown }) {
    let command: OrderCommand;
    try {
      command = parseOrderCommand(request.body);
    } catch (error) {
      return { status: 400, body: (error as TypeError).message };
    }

    const status = await this.#service.handle(command);
    if (isSuccess(status)) {
      return { status: 204 };
    }

    return {
      status: status.errorMessage === "order-not-found" ? 404 : 422,
      body: status.errorMessage,
    };
  }
}
```
