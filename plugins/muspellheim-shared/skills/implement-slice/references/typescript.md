# TypeScript

- [Conventions](#conventions)
- [Types](#types)
- [Rejection](#rejection)
- [Aggregate and DCB](#aggregate-and-dcb)
- [Read Model and Query](#read-model-and-query)
- [Process Manager](#process-manager)
- [Given-When-Then Runner with Vitest](#given-when-then-runner-with-vitest)

## Conventions

- Place the tests and the code in `src/`, unless the project conventions say
  otherwise.
- Define data with `type` wrapped in `Readonly<>` and behavior with `interface`.
  Contracts of the shell like services, gateways and repositories are an
  `interface`.
- Use camelCase for values and functions and PascalCase for types
  (`DoSomethingCommand`). The `type` of a message keeps the ESDM name
  (`"do-something"`).

## Types

- `object` → `Readonly<{ … }>`, `array` → `readonly T[]`
- `oneOf` → union, mark the properties of the other alternatives as `?: never`
- `allOf` → intersection
- `enum` or `const` → union of literal types
- `$ref` → the referenced type

```typescript
type DoSomethingCommand = Readonly<{
    type: "do-something";
    data: DoSomethingCommandData;
}>;

type SomethingHappenedEvent = Readonly<{
    type: "something-happened";
    data: SomethingHappenedEventData;
}>;

type GetSomethingQuery = Readonly<{
    type: "get-something";
    parameters: GetSomethingQueryParameters;
}>;
```

## Rejection

```typescript
class Rejection extends Error {
    constructor(readonly invariant: string) {
        super(`Rejected: ${invariant}`);
        this.name = "Rejection";
    }
}
```

## Aggregate and DCB

```typescript
const initialState: State = {
    // ...
};

function decide(state: State, command: Command): Event[] {
    switch (command.type) {
        // ... return [events] or throw new Rejection("invariant-name")
    }
}

function evolve(state: State, event: Event): State {
    switch (event.type) {
        // ...
    }
}

function evolveAll(state: State, events: readonly Event[]): State {
    return events.reduce(evolve, state);
}

// DCB only
function consults(command: Command): EventQuery {
    // ...
}
```

## Read Model and Query

```typescript
const initialReadModel: ReadModel = {
    // ...
};

function project(readModel: ReadModel, event: Event): ReadModel {
    switch (event.type) {
        // ...
    }
}

function projectAll(readModel: ReadModel, events: readonly Event[]): ReadModel {
    return events.reduce(project, readModel);
}

function getSomething(
    readModel: ReadModel,
    query: GetSomethingQuery,
): GetSomethingQueryResult {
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

function evolve(state: State, trigger: Trigger): State {
    // ...
}

function react(state: State, trigger: Trigger): Reaction {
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
        const state = unit.evolveAll(unit.initialState, given.map(toEvent));
        const decide = () =>
            unit.decide(state, { type: when.command, data: when.data });
        if (then.rejection) {
            expect(decide).toThrow(
                expect.objectContaining({
                    invariant: then.rejection.invariant,
                }),
            );
        } else {
            expect(decide()).toEqual(then.events.map(toEvent));
        }
    } else {
        const readModel = unit.projectAll(
            unit.initialReadModel,
            given.map(toEvent),
        );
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
