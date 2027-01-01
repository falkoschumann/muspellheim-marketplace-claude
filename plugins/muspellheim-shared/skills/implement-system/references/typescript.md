# TypeScript Conventions

This file contains the basics for every task. Read the following files only when
the task needs them:

- [Command](typescript/command.md): aggregate, DCB, command handler in the
  application and its use in the UI
- [Query](typescript/query.md): read model, projection, query handler in the
  application and its use in the UI
- [Process Manager](typescript/process-manager.md): reaction, state and timers
- [Process Manager with Timers](typescript/process-manager-timers.md): only when
  a process manager has timers or its events must not get lost
- [Policy](typescript/policy.md): stateless reaction that emits commands
- [Event Handler](typescript/event-handler.md): side effects and idempotency
- [Event Delivery](typescript/event-delivery.md): deliver events to policies,
  event handlers and process managers, handle rejected commands
- [Event Consumer](typescript/event-consumer.md): only when events must not get
  lost or a process manager has timers
- [Event Store](typescript/event-store.md): interface with queries and append
  condition, implementation and use in tests
- [Nullables](typescript/nullables.md): infrastructure wrappers and tests
  without mocks

Contents of this file:

- [Directory Structure](#directory-structure)
- [Common Types](#common-types)
- [Value Object and Entity](#value-object-and-entity)

## Directory Structure

The code should reflect the model:

```plaintext
src/
├── application                  # use cases, ports, parsing of DTOs
│   ├── <service>.ts             # command and query handlers
│   ├── <process-manager>.ts     # state, evolve, react, isEnded
│   ├── <event-handler>.ts       # handle
│   └── event-publisher.ts       # optional, delivers events to listeners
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

Use small helpers to parse DTOs of commands and queries. If the canvas names a
schema library, use it instead.

```typescript
export function parseObject(
  value: unknown,
  name: string,
): Record<string, unknown> {
  if (typeof value !== "object" || value === null || Array.isArray(value)) {
    throw new TypeError(`${name} is not an object`);
  }

  return value as Record<string, unknown>;
}

export function parseString(value: unknown, name: string): string {
  if (typeof value !== "string" || value === "") {
    throw new TypeError(`${name} is not a non-empty string`);
  }

  return value;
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
