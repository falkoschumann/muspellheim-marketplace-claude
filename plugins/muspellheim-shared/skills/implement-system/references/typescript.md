# TypeScript Conventions

- [Directory Structure](#directory-structure)
- [Common Types](#common-types)
- [Value Object and Entity](#value-object-and-entity)
- [Aggregate and DCB](#aggregate-and-dcb)
- [Read Model and Query](#read-model-and-query)
- [Process Manager](#process-manager)
- [Infrastructure](#infrastructure)
- [Application](#application)
- [UI](#ui)

## Directory Structure

The code should reflect the model:

```plaintext
src/
├── application                  # use cases, ports, parsing of DTOs
│   ├── <service>.ts             # command and query handlers
│   ├── <process-manager>.ts     # state, evolve, react, isEnded
│   └── <event-handler>.ts       # handle
├── domain/                      # pure functional, no I/O
│   ├── <bounded-context>/       # one folder per bounded context
│   │   ├── <aggregate>.ts       # commands, events, state, decide, evolve
│   │   ├── <dcb>.ts             # commands, decide, evolve, consults
│   │   ├── <read-model>.ts      # queries, read model, project
│   │   ├── <domain-service>.ts  # functions
│   │   ├── events.ts            # events without aggregate
│   │   ├── entities.ts          # entities
│   │   └── value-objects.ts     # value objects
│   └── <policy>.ts              # react
├── infrastructure/              # nullable infrastructure wrappers
├── ui/                          # user interface
└── main.ts                      # composition root
```

## Common Types

Command and event have a type and data. Define commands and events as
discriminated union.

```typescript
export type Command<T extends string = string, D = unknown> = Readonly<{
  type: T;
  data: D;
}>;
export type Event<T extends string = string, D = unknown> = Readonly<{
  type: T;
  data: D;
  tags?: readonly string[];
}>;
```

Rejections have an invariant and optionally additional properties. Define
rejections as discriminated union.

```typescript
export type Rejection<I extends string = string> = Readonly<{ invariant: I }>;
```

Example:

```typescript
type Item = object;

type OrderCommand =
  | { type: "place-order"; data: { orderId: string; items: Item[] } }
  | { type: "cancel-order"; data: { orderId: string; reason: string } };

type OrderEvent =
  | {
      type: "order-placed";
      data: { orderId: string; items: Item[] };
      tags: readonly string[];
    }
  | {
      type: "order-cancelled";
      data: { orderId: string; reason: string };
      tags: readonly string[];
    };

type OrderRejection =
  | { invariant: "order-already-exists"; orderId: string }
  | { invariant: "order-not-found"; orderId: string }
  | { invariant: "order-already-shipped"; orderId: string }
  | { invariant: "empty-order" };
```

## Value Object and Entity

Throw a `TypeError` when the schema or an invariant is violated and use factory
methods for parsing. Use branded types for typing primitives.

Example:

```typescript
type Amount = number & { readonly __brand: "Amount" };

function createAmount(value: number): Amount {
  if (!Number.isInteger(value)) {
    throw new TypeError("Amount is not an integer");
  }
  if (value < 0) {
    throw new TypeError("Amount is negative");
  }

  return value as Amount;
}
```

Name the unit test of an invariant after the invariant in the model:

```typescript
test("period-starts-before-it-ends", () => {
  const input = { start: "2027-02-01", end: "2027-01-31" };

  const call = () => createPeriod(input);

  expect(call).toThrow(new TypeError("Period ends before it starts"));
});
```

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

## Read Model and Query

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

## Process Manager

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

## Infrastructure

That store saves an event stream and follows the
[Dynamic Consistency Boundaries Specification](https://dcb.events/specification/).
An alternative store implementation load and save the state instead of the
events.

```typescript
export type QueryItem = Readonly<
  { types: string[] } | { tags: string[] } | { types: string[]; tags: string[] }
>;

export type EventQuery = Readonly<{
  items: readonly QueryItem[];
}>;

export class Query {
  static fromItems(...items: readonly QueryItem[]) {
    if (items.length === 0) {
      throw new TypeError("Items is empty");
    }

    return new Query(items);
  }

  static all() {
    return new Query([]);
  }

  readonly items: readonly QueryItem[];
  readonly isAll: boolean;

  private constructor(items: readonly QueryItem[]) {
    this.items = items;
    this.isAll = items.length === 0;
  }
}

export type ReadOptions = Readonly<{
  after?: SequencePosition;
  limit?: number;
}>;

export type SequencePosition = number;
export type SequencedEvent<E extends Event> = Readonly<{
  event: E;
  position: SequencePosition;
}>;

export type AppendCondition = Readonly<{
  failIfEventsMatch: Query;
  after?: SequencePosition;
}>;

export interface EventStore {
  read<E extends Event>(
    query: Query,
    options?: ReadOptions,
  ): Promise<SequencedEvent<E>[]>;
  append<E extends Event>(
    events: E | readonly E[],
    condition?: AppendCondition,
  ): Promise<void>;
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

## UI

Example:

```typescript
class OrderController {
  #service;

  constructor(service: OrderService) {
    this.#service = service;
  }

  async handle(request: { body: OrderCommand }) {
    const status = await this.#service.handle(request.body);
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
