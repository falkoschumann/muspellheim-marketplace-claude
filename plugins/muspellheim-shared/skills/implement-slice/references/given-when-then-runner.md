# Given-When-Then Runner

The scenarios in `docs/domain/**/*.esdm.yaml` with `kind: feature` are the
acceptance criteria of the domain. A generic test runner reads the YAML and runs
every scenario, so model and code cannot drift apart: adding a scenario to the
model adds a test. The runner is test infrastructure, not domain code; place it
next to the tests and let the module boundary rules allow it to import the
domain.

The header of `schemas/given-when-then/v1.yaml` describes the shape of each
feature variant.

## Behavior

- Find every `*.esdm.yaml` under `docs/domain/` (without `schemas/`), split
  multi-document files and keep the documents with `kind: feature`. Use a YAML
  parser that resolves anchors and aliases.
- One test suite per feature, one test per scenario, named after their `name`.
- Turn each `given` and `then` event into `{ type: event, data }` and the `when`
  into a command `{ type: command, data }` or a query
  `{ type: query, parameters }`.
- Dispatch on the key in `scope`:
    - **`aggregate`, `dynamicConsistencyBoundary`:** fold `given` with `evolve`
      from `initialState`, run `decide`. Expect `then.events` as the exact,
      ordered list, or a thrown `Rejection` whose invariant equals
      `then.rejection.invariant`.
    - **`readModel`:** fold `given` with `project` from `initialReadModel`.
      Expect `then.readModel` to equal the read model, or run the query and
      expect `then.result`.
    - **`processManager`:** fold `given` with `evolve`, then run `react` and
      `evolve` with the trigger. Compare `emits`, `setTimers`, `cancelTimers`,
      `state` and `ended` when present; missing lists are empty.
- Look up the implementation by model name in a registry per bounded context,
  like `{ aggregates: { "todo-list": { initialState, decide, evolve } } }`.
- Mark the scenarios of units the registry does not know yet as pending. Once
  the unit is registered, a scenario that refers to an unknown command, event or
  query fails instead of being skipped.
