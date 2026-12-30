---
name: domain-model
description:
  Creates a domain model with ESDM at `docs/domain/`, optionally with Domain
  Storytelling and Given-When-Then scenarios. Use to create, update or review a
  domain model, e.g. for DDD; to define bounded contexts, aggregates, DCB,
  entities, value objects, commands, queries and events; to explore the domain
  or test behavior.
---

# Model Domain

Model a domain with me using [ESDM](https://www.esdm.io) (Event-Sourced Domain
Modeling), applying Domain-Driven Design and Event Sourcing.

## Workflow

The domain model is stored in `docs/domain/`. Run all `esdm` commands in this
directory.

1. Check with `esdm version` if the CLI is installed. If the CLI is not
   installed, suggest installing it and stop.
2. If the `schemas/` directory is missing, install the schemas with
   `esdm add-schema`. If `esdm` reports an outdated schema, update the schemas
   with `esdm update-schema`. Never change the schemas and ensure a project
   formatter ignores them, e.g. in `.prettierignore`.
3. Read the ESDM schemas including comments. The schemas define the entire
   vocabulary, the file conventions, and the project layout you must follow.
   `core` is always needed, `domain-storytelling` and `given-when-then` are
   optional extensions.
4. Read existing model, if any. When a finished implementation is not committed
   yet, propose to commit it with the `commit-changes` skill before you change
   the model.
5. Propose to create stories using Domain Storytelling to explore the domain.
6. Interview me about the domain. Ask what we are modeling, who the actors are,
   which events happen, where the consistency boundaries sit, and how the things
   involved are identified. Ask one question at a time and phrase the questions
   in the vocabulary from the schemas.
7. When we create or change domain stories, write only the stories first and ask
   me to review them. Revise them until I approve them, and only then create or
   change the core model.
8. When you have enough context, propose the model following the conventions
   from the schemas. Before you create or update any YAML files, ask me to
   confirm.
9. Propose Given-When-Then scenarios for the model. List only their names first
   and ask me to confirm them before you write the YAML files.
10. Verify the model against the [checklist](#checklist).
11. When the model has changed, stop, ask me to review the changed files and
    propose a commit with the `commit-changes` skill. My confirmation of the
    proposal in step 8 does not replace this review. Do not change code before
    the commit.
12. When the model is committed and code exists, propose to implement the
    changes with the `implement-system` skill.

Run `esdm lint --warnings-as-errors` every time after you have written files and
we will work through any findings together. Continue with the next step only
when the linter passes.

## Conventions

Follow the project layout from the core schema with these file names.

- Domain root: `domain.esdm.yaml` including subdomains and
  `external-systems.esdm.yaml`.
- `stories/`: one file `{name}.esdm.yaml` per domain story.
- `integration/`: one file `{name}.{kind}.esdm.yaml` per policy, process
  manager, event handler, context mapping and feature of a process manager.
- One directory per bounded context:
  - `bounded-context.esdm.yaml`.
  - One file `{name}.{kind}.esdm.yaml` per aggregate, DCB, read model, domain
    service and feature. Commands and aggregate events belong to the file of
    their aggregate or DCB, queries to their read model.
  - One file each for all `actors`, `entities`, `value-objects` and
    free-standing `events`, e.g. `actors.esdm.yaml`.

### Given-When-Then Scenarios

Write as few scenarios as possible: each one must catch a plausible bug that no
other scenario catches. Name them `<outcome>[-when-<condition>]`, e.g.
`book-is-not-lent-when-already-lent`.

For aggregates and DCBs:

- One success case per command, combining several allowed special cases, and one
  scenario per further outcome of a command constraint.
- One rejection per pair of command and invariant it can violate, violating only
  this invariant. Add another one only for an independent way to violate it.
- Use boundary values: the last allowed value in the success case, the first
  forbidden one in the rejection.
- For every `criteria` of a DCB, put an event that does not match it into the
  history of one scenario, so that counting it would change the result.

For read models:

- One scenario per query for each of: no data, events that build up the read
  model, events that change or remove something. Add another one only if a rule
  needs other parameter values.
- Every projection and query constraint must affect an expected result. Put the
  last included and first excluded value of a filter into the same history, and
  choose values so that leaving out any sort key changes the order.

For process managers:

- One scenario per reaction to an event or timer, or one per outcome if its rule
  branches. Expect all effects at once: commands, timers, state and the end of
  the instance.
- One scenario with `emits: []` for every constraint that prevents a reaction,
  and for every late, swapped or duplicate event the process manager must
  tolerate.
- Every emitted command, timer and end condition must appear in an expected
  result.
- In one scenario, put an event of another instance into the history that would
  change the result if it were not ignored.

## Checklist

- [ ] `esdm lint --warnings-as-errors` runs with exit code 0.
- [ ] Objects with an identity are modeled as `entity`, all others as
      `value object`. Aggregates use entities where necessary.
- [ ] Invariants are rules that must hold over the state of an aggregate,
      including its transitions, over the consulted events of a DCB, over the
      state of a process manager, or over the data of an entity or a value
      object.
- [ ] Invariants are named after what always holds, not after an action, e.g.
      `shipped-order-is-paid` instead of `ship-only-paid-orders`.
- [ ] Every invariant has a single reason to fail. If violations need different
      explanations, split it.
- [ ] Artificial keys, such as a UUID or an auto-incrementing value, do not
      require an invariant to ensure their uniqueness. Any violation is a
      technical issue, not a domain-related one.
- [ ] Constraints of commands are rules for when and which events are published.
- [ ] Constraints of queries are rules for filtering, sorting, limiting,
      paradigm-specific traversal.
- [ ] Rules about which data a read model contains belong to its projections,
      not to query constraints.
- [ ] Constraints of event handlers, policies and process managers are rules
      under which the handler, policy or process manager runs.
- [ ] Empty schemas are written as `{}`, e.g. for a command without payload.
- [ ] Schemas are closed with `additionalProperties: false` by default.
- [ ] Schemas of aggregates, entities, value objects and read models are
      referenced with the
      [reference notation](https://www.esdm.io/reference/reference-notation/)
      instead of copied, e.g.
      `$ref: esdm:domain=library/bounded-context=catalog/aggregate=book`.
- [ ] When a `Makefile` exists, the target `check` runs
      `esdm lint --warnings-as-errors`.

The linter does not check the following, so you must check them manually:

- [ ] All `$ref: esdm:` references resolve.
- [ ] Domain stories use the names of the model, and every step of a `to-be`
      story that the system supports has a matching command or query.
- [ ] All `data` in Given-When-Then scenarios conforms to the schemas of the
      corresponding objects like events, commands, ... in the model.
- [ ] For aggregates, DCBs, read models and process managers: leaving out any
      constraint, projection, reaction or invariant that a scenario can violate
      makes at least one scenario fail.
