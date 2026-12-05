# TypeScript

- [Conventions](#conventions)
- [Types](#types)
- [Rejection](#rejection)
- [Aggregate and DCB](#aggregate-and-dcb)
- [Read Model and Query](#read-model-and-query)
- [Process Manager](#process-manager)
- [Given-When-Then Runner with Vitest](#given-when-then-runner-with-vitest)

## Conventions

- Place the code in `src/`, unless the project conventions say otherwise.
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

Return the `Rejection` as a value; throw only for programming errors and
failures of the shell. A caller that gets a `Rejection` returns it unchanged.

```typescript
type Rejection = Readonly<{ type: "rejection"; invariant: string }>;

function reject(invariant: string): Rejection {
    return { type: "rejection", invariant };
}

function isRejection(value: unknown): value is Rejection {
    return (
        typeof value === "object" &&
        value !== null &&
        "type" in value &&
        value.type === "rejection"
    );
}

function createTitle(value: string): Title | Rejection {
    const title = value.trim();
    return title === "" ? reject("title-not-empty") : title;
}
```

## Aggregate and DCB

```typescript
const initialState: State = {
    // ...
};

type Decision = Event[] | Rejection;

function decide(state: State, command: Command): Decision {
    switch (command.type) {
        case "add-todo": {
            const title = createTitle(command.data.title);
            if (isRejection(title)) return title;
            // ... return [events] or reject("invariant-name")
        }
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
        const result = unit.decide(state, {
            type: when.command,
            data: when.data,
        });
        expect(result).toEqual(
            then.rejection
                ? { type: "rejection", invariant: then.rejection.invariant }
                : then.events.map(toEvent),
        );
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
