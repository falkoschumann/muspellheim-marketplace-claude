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
4. Read existing model, if any.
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
9. Propose to create Given-When-Then scenarios for the model.
10. When the model has changed and code exists, propose to implement the changes
    with the `implement-system` skill.
11. Verify the model against the [checklist](#checklist) before you finish.

Run `esdm lint --warnings-as-errors` every time after you have written files and
we will work through any findings together. Continue with the next step only
when the linter passes.

## Conventions

Follow the project layout from the core schema with these file names.

- Domain root: `domain.esdm.yaml` including subdomains and
  `external-systems.esdm.yaml`.
- `stories/`: one file `{name}.esdm.yaml` per domain story.
- `integration/`: one file `{name}.{kind}.esdm.yaml` per policy, process
  manager, event handler and context mapping.
- One directory per bounded context:
  - `bounded-context.esdm.yaml`.
  - One file `{name}.{kind}.esdm.yaml` per aggregate, DCB, read model, domain
    service and feature. Commands and aggregate events belong to the file of
    their aggregate or DCB, queries to their read model.
  - One file each for all `actors`, `entities`, `value-objects` and
    free-standing `events`, e.g. `actors.esdm.yaml`.

## Checklist

- [ ] `esdm lint --warnings-as-errors` runs with exit code 0.
- [ ] Objects with an identity are modeled as `entity`, all others as
      `value object`. Aggregates use entities where necessary.
- [ ] Invariants are rules that must hold over the state of an aggregate, a DCB
      or a process manager or, respectively the data of an entity or a value
      object.
- [ ] Invariants are named after what always holds, not after an action, e.g.
      `shipped-order-is-paid` instead of `ship-only-paid-orders`.
- [ ] Artificial keys, such as a UUID or an auto-incrementing value, do not
      require an invariant to ensure their uniqueness. Any violation is a
      technical issue, not a domain-related one.
- [ ] Constraints of commands are rules when and which conditional events are
      published.
- [ ] Constraints of queries are rules for filtering, sorting, limiting,
      paradigm-specific traversal.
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
