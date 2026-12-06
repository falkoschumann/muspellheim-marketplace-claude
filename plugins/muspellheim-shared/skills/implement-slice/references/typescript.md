# TypeScript

- [Conventions](#conventions)
- [Types](#types)
- [Result and Rejection](#result-and-rejection)
- [Value Object and Entity](#value-object-and-entity)
- [Aggregate and DCB](#aggregate-and-dcb)
- [Read Model and Query](#read-model-and-query)
- [Process Manager](#process-manager)
- [Application Layer](#application-layer)
- [Given-When-Then Runner with Vitest](#given-when-then-runner-with-vitest)

## Conventions

Example directory structure:

```plaintext
src/
├── application/                 # use cases, ports, parsing of DTOs
├── domain/                      # functional core, pure, no I/O
│   ├── <bounded-context>/       # one folder per bounded context
│   │   ├── <aggregate>.ts       # commands, events, state, decide, evolve
│   │   ├── <dcb>.ts             # commands, decide, evolve, consults
│   │   ├── <read-model>.ts      # queries, read model, project
│   │   ├── events.ts            # events without aggregate
│   │   ├── entities.ts          # all entities
│   │   └── value-objects.ts     # all value objects
│   └── integration/             # spanning the bounded contexts
│       ├── <process-manager>.ts # state, evolve, react, isEnded
│       └── <policy>.ts          # react
├── infrastructure/              # nullable infrastructure wrappers
├── ui/                          # user interface
└── index.ts                     # composition root
```

## Types

Besides `Readonly<{ … }>` for `object` and `readonly T[]` for `array`:

- `oneOf` → union, mark the properties of the other alternatives as `?: never`
- `allOf` → intersection

## Result and Rejection

```typescript
export type Rejection = Readonly<{ invariant: string }>;

export type Result<T> =
  | Readonly<{ ok: true; value: T }>
  | Readonly<{ ok: false; rejection: Rejection }>;

export const Result = Object.freeze({
  ok: <T>(value: T): Result<T> => ({ ok: true, value }),
  reject: <T = never>(invariant: string): Result<T> => ({
    ok: false,
    rejection: { invariant },
  }),
});
```

## Value Object and Entity

Define a value object as a branded type with a constructor function.

```typescript
export type Amount = number & { readonly __brand: "Amount" };

export function createAmount(value: number): Result<Amount> {
  return Number.isInteger(value) && value >= 0
    ? Result.ok(value as Amount)
    : Result.reject("amount-is-not-negative");
}
```

## Aggregate and DCB

```typescript
export type InvoiceCommand =
  | Readonly<{ type: "create-draft"; data: CreateDraftData }>
  | Readonly<{ type: "issue-invoice"; data: IssueInvoiceData }>;

export type InvoiceEvent =
  | Readonly<{ type: "draft-created"; data: DraftCreatedData }>
  | Readonly<{ type: "invoice-issued"; data: InvoiceIssuedData }>;

export const initialState: InvoiceState = {/* ... */};

export function decide(
  state: InvoiceState,
  command: InvoiceCommand,
): Result<readonly InvoiceEvent[]> {
  switch (command.type) {
    case "create-draft":
    // ... return Result.ok([events]) or Result.reject("invariant-name")
  }
}

export function evolve(state: InvoiceState, event: InvoiceEvent): InvoiceState {
  switch (event.type) {
    case "draft-created":
    // ... return new state
  }
}

// DCB only
export function consults(command: InvoiceCommand): EventQuery {
  // ...
}
```

## Read Model and Query

```typescript
export type InvoiceQuery = Readonly<{
  type: "get-invoice";
  parameters: GetInvoiceParameters;
}>;

export const initialReadModel: InvoiceReadModel = {/* ... */};

export function project(
  readModel: InvoiceReadModel,
  event: InvoiceEvent,
): InvoiceReadModel {
  switch (event.type) {
    case "draft-created":
    // ... return new read model
  }
}

export function getInvoice(
  readModel: InvoiceReadModel,
  query: InvoiceQuery,
): GetInvoiceResult {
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

## Application Layer

Parse a DTO with the constructor functions of the domain and pass a `Rejection`
on unchanged:

```typescript
function parseCreateDraft(dto: { amount: number }): Result<InvoiceCommand> {
  const amount = createAmount(dto.amount);
  if (!amount.ok) return amount;
  return Result.ok({ type: "create-draft", data: { amount: amount.value } });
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
        ? { ok: false, rejection: { invariant: then.rejection.invariant } }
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
