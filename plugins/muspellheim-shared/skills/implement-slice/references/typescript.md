# TypeScript

- [Conventions](#conventions)
- [Types](#types)
- [Result](#result)
- [Value Object](#value-object)
- [Entity](#entity)
- [Aggregate and DCB](#aggregate-and-dcb)
- [Read Model and Query](#read-model-and-query)
- [Process Manager](#process-manager)
- [Given-When-Then Runner with Vitest](#given-when-then-runner-with-vitest)

## Conventions

Example directory structure:

```plaintext
src/
├── application/               # use cases, ports
├── domain/                    # functional core, pure, no I/O
│   ├── bounded-context/       # a bounded context per folder
│   |   ├── aggregate.ts       # aggregate: commands, events, state, decide, evolve
│   |   ├── dcb.ts             # DCB: commands, decide, evolve, consults
│   |   ├── events.ts          # events without aggregate
│   |   ├── read-model.ts      # read-model: queries, schema, projection
│   |   ├── entities.ts        # all entities
│   |   └── value-objects.ts   # all value objects
|   └── process-manager.ts     # process manager: react, evolve
├── infrastructure/            # adapters: Postgres, outbox, ACL
├── ui/                        # GUI, HTTP, inbound events, DTO parser
└── index.ts                   # composition root
```

## Types

- `object` → `Readonly<{ … }>`
- `array` → `readonly T[]`
- `oneOf` → union, mark the properties of the other alternatives as `?: never`
- `allOf` → intersection
- `enum` or `const` → union of literal types
- `$ref` → the referenced type

## Result

Domain errors are return values, not exceptions.

```typescript
export type Result<T, E = string> =
  | { readonly ok: true; readonly value: T }
  | { readonly ok: false; readonly error: E };

export const Result = Object.freeze({
  ok: <T>(value: T): Result<T, never> => ({ ok: true, value }),
  error: <E>(error: E): Result<never, E> => ({ ok: false, error }),
});
```

## Value Object

Define a value object as branded type and create them via factory method and
validate invariants.

```typescript
export type Cent = number & { readonly __brand: "Cent" };

export function moneyFromCents(value: number): Result<Cent> {
  return Number.isInteger(value) && value >= 0
    ? Result.ok(value as Cent)
    : Result.error("invalid-amount");
}
```

## Entity

Provide a factory method to create and validate invariants.

## Aggregate and DCB

Define commands and events as typed objects. Use a factory method to parse a
command and validate invariants of value objects and entities from a DTO.

```typescript
type InvoiceCommand =
  { type: "create-draft"; data: {} } | { type: "issue-invoice"; data: {} };

function createDraft({ amount }: { amount: number }): InvoiceCommand {
  return {
    type: "create-draft",
    data: { amount: moneyFromCents(amount) /* ... */ },
  };
}

type InvoiceEvent =
  { type: "draft-created"; data: {} } | { type: "invoice-issued"; data: {} };

function decide(
  state: InvoiceState | undefined,
  command: InvoiceCommand,
): Result<InvoiceEvent[]> {
  switch (command.type) {
    case "create-draft": {
      // ... return Result.ok([events]) or Result.error("invariant-name")
    }
  }
}

function evolve(
  state: InvoiceState | undefined,
  event: InvoiceEvent,
): InvoiceState {
  switch (event.type) {
    case "draft-created": {
      // ... return new state
    }
  }
}

// DCB only
function consults(command: Command): EventQuery {
  // ...
}
```

## Read Model and Query

Define queries as typed objects. Use a factory method to parse a query and
validate invariants of value objects and entities from a DTO.

```typescript
function project(
  readModel: InvoiceReadModel | undefined,
  event: InvoiceEvent,
): InvoiceReadModel {
  switch (event.type) {
    case "draft-created": {
      // ... return new read model
    }
  }
}

type InvoiceQuery = { type: "get-invoice"; parameters: {} };

function getInvoice(
  readModel: InvoiceReadModel,
  query: InvoiceQuery,
): InvoiceQueryResult {
  // ...
}
```

## Process Manager

```typescript
type Trigger = Event | Readonly<{ type: "timer"; timer: TimerName }>;

type Reaction = Readonly<{
  commands: readonly Command[];
  setTimers: readonly TimerName[];
  cancelTimers: readonly TimerName[];
}>;

function react(state: State, trigger: Trigger): Reaction {
  // ...
}

function evolve(state: State, trigger: Trigger): State {
  // ...
}

function isEnded(state: State): boolean {
  // ...
}
```

## Given-When-Then Runner with Vitest

A sketch for aggregates and read models; add DCBs and process managers the same
way when the model contains them.

```typescript
import { readFileSync } from "node:fs";
import { globSync } from "glob";
import { parseAllDocuments } from "yaml";
import { describe, expect, it } from "vitest";

import { registry } from "./registry";

const features = globSync("docs/domain/**/*.esdm.yaml", {
  ignore: "docs/domain/schemas/**",
})
  .flatMap((file) => parseAllDocuments(readFileSync(file, "utf8")))
  .map((doc) => doc.toJS())
  .filter((doc) => doc?.kind === "feature");

const toEvent = ({ event, data }) => ({ type: event, data });

for (const feature of features) {
  describe(feature.name, () => {
    const unit = lookup(feature.scope);
    for (const scenario of feature.scenarios) {
      if (unit) {
        it(scenario.name, () => run(feature.scope, unit, scenario));
      } else {
        it.todo(scenario.name);
      }
    }
  });
}

function lookup(scope) {
  if (scope.aggregate) return registry.aggregates[scope.aggregate];
  if (scope.readModel) return registry.readModels[scope.readModel];
  throw new Error(`Unsupported feature scope ${JSON.stringify(scope)}`);
}

function run(scope, unit, { given = [], when, then }) {
  if (scope.aggregate) {
    const state = given.map(toEvent).reduce(unit.evolve, unit.initialState);
    const result = unit.decide(state, {
      type: when.command,
      data: when.data,
    });
    expect(result).toEqual(
      then.rejection
        ? { ok: false, error: then.rejection.invariant }
        : { ok: true, value: then.events.map(toEvent) },
    );
  } else {
    const readModel = given
      .map(toEvent)
      .reduce(unit.project, unit.initialReadModel);
    if ("readModel" in then) {
      expect(readModel).toEqual(then.readModel);
    } else {
      const query = unit.queries[when.query];
      expect(query, `query ${when.query}`).toBeDefined();
      expect(
        query(readModel, {
          type: when.query,
          parameters: when.parameters ?? {},
        }),
      ).toEqual(then.result);
    }
  }
}
```
