# Domain

- [Types](#types)
- [Rejection](#rejection)
- [Value Object and Entity](#value-object-and-entity)
- [Aggregate and DCB](#aggregate-and-dcb)
- [Read Model and Query](#read-model-and-query)
- [Process Manager](#process-manager)
- [Tests](#tests)

The domain code is pure functional without I/O. All data is immutable. Pass the
current time, random values and generated identities in as data, which is why a
command like `add-todo` carries the `todoId` in its data.

Use one module per bounded context and inside it one module per consistency unit
and read model, mirroring `docs/domain/<bounded-context>/`.

## Types

Commands and events have a `type` and a `data` property, queries a `type` and a
`parameters` property. The `type` is the ESDM name unchanged (`"todo-added"`),
so the Given-When-Then runner maps the YAML to code without a lookup table. The
`type` discriminates the variants of a message union.

Map each ESDM schema to an immutable type:

- `object` → immutable record
- `array` → immutable list
- `oneOf` → sum type (tagged union) of the alternatives
- `allOf` → composition of the parts
- `enum` or `const` → closed set of literal values
- `$ref` → the referenced type

```plaintext
DoSomethingCommand = { type: "do-something", data: DoSomethingCommandData }
SomethingHappenedEvent = { type: "something-happened", data: SomethingHappenedEventData }
GetSomethingQuery = { type: "get-something", parameters: GetSomethingQueryParameters }
GetSomethingQueryResult = { something: Something }
```

## Rejection

A violated invariant results in a `Rejection` that carries the invariant's name
from the model. Return it as a value, like a result type, or throw it as an
exception, whichever is idiomatic in the language; the language reference says
which. The runner compares it with `then.rejection.invariant`, the user
interface turns it into a message for the user.

```plaintext
Rejection = { invariant: InvariantName }
```

## Value Object and Entity

An invariant of a value object or entity needs only the data of the value
itself. A constructor function verifies it and rejects with a `Rejection`.

```plaintext
createSomething(data) → Something or Rejection
```

## Aggregate and DCB

- `initialState`: the state before any event.
- `decide(state, command) → Event[] or Rejection`: checks the invariants,
  applies the command's `constraints` and returns the events in the order they
  demand, or rejects with a `Rejection`. An empty list is valid, for example for
  an idempotent command.
- `evolve(state, event) → State`: applies an event. It never fails and never
  decides; normalization like trimming happens in `decide`, the event carries
  the normalized value.
- `consults(command) → EventQuery`: DCB only, the event types and tags the
  decision needs.

```plaintext
decide(state, command) → Event[] or Rejection
  match command.type
    case ... → [events] or Rejection(invariant)

evolve(state, event) → State
  match event.type
    case ... → new state

evolveAll(state, events) → State
  fold events with evolve starting at state
```

## Read Model and Query

- `initialReadModel`: the read model before any event.
- `project(readModel, event) → ReadModel`: one branch per projection `rule`.
  Events of other aggregates or bounded contexts come with their full reference.
- `<query>(readModel, query) → QueryResult`: a pure function that applies the
  parameter defaults of the schema and implements all `constraints` of the
  query: filtering, ordering and derived values.

```plaintext
project(readModel, event) → ReadModel
  match event.type
    case ... → new read model

projectAll(readModel, events) → ReadModel
  fold events with project starting at readModel
```

## Process Manager

A trigger is an incoming event or a fired timer.

- `initialState`: the state of a new instance.
- `evolve(state, trigger) → State`: applies a trigger to the instance state.
- `react(state, trigger) → Reaction`: decides the commands to emit and the
  timers to set or cancel, based on the state before the trigger.
- `isEnded(state) → boolean`: whether the instance is retired.

```plaintext
Reaction = { commands: Command[], setTimers: TimerName[], cancelTimers: TimerName[] }
```

A policy is stateless: only `react(event) → Command[]`.

## Tests

- The scenarios of the feature files run through the
  [Given-When-Then runner](given-when-then-runner.md). Do not copy them into
  test code. Register the unit with the runner to switch its scenarios from
  pending to active.
- Feature files do not cover value objects and entities. Write unit tests for
  each of their invariants, with a valid and an invalid value.
