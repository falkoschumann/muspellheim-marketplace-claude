---
name: domain-model
description:
  Design the domain with Domain-Driven Design as an ESDM model in docs/domain/,
  from domain stories to bounded contexts, aggregates, events, read models and
  Given-When-Then scenarios. Use when a feature needs model changes before code,
  or when asked to model or review the domain or its ubiquitous language. Not
  for implementing the model in code.
---

Design the domain as an [ESDM](https://www.esdm.io) (Event-Sourced Domain
Modeling) model in `docs/domain/`. Act as a Domain-Driven Design and Event
Sourcing expert and work the model out with me in a dialog.

## Workflow

Run all `esdm` commands in `docs/domain/`. When the CLI is missing, stop and
propose to install it.

Read each schema completely, including the comments, before you use it. The
schemas define the vocabulary, the file conventions and the project layout, and
contain modeling rules the linter does not check. `core` is always needed,
`domain-storytelling` and `given-when-then` are optional extensions.

1. **Prepare:** Run `esdm add-schema` when `schemas/` is missing, and
   `esdm update-schema` when the linter reports a drift. Never edit the schemas.
   When the project uses Prettier, make sure `.prettierignore` contains
   `docs/domain/schemas/`. Read the existing model, if there is one.
2. **Tell domain stories (optional):** When the domain is still unclear, offer
   [Domain Storytelling](#domain-storytelling).
3. **Interview:** Before producing any YAML for the [core model](#core-model),
   ask me what we are modeling, who the actors are, which events happen, where
   the consistency boundaries sit, and how things are identified. Ask one
   question at a time, in the vocabulary of the schemas. Skip what is already
   answered.
4. **Model the core:** Propose the [core model](#core-model) and write it after
   my confirmation.
5. **Specify scenarios (optional):** Offer [Given-When-Then](#given-when-then)
   scenarios. When they reveal a gap in the model, go back to step 4.

Run `esdm lint --warnings-as-errors` after each step that writes files, and work
through the findings with me. A warning may remain only while it points to a
part a later step adds. Then go through the [checklist](#checklist) for `core`
and the extensions the model uses.

When I only ask for a review, read the model and the schemas it uses, run the
linter, go through the [checklist](#checklist) and report the findings without
changing files.

## Domain Storytelling

Read `schemas/domain-storytelling/v1.yaml` before you write a story. A story
needs the `domain` it is scoped to, so create that document first.

- Let me tell the story sentence by sentence, and repeat each sentence in plain
  language before you add it.
- Start `as-is`, `coarse-grained`, `pure`. Refine or tell a `to-be` story only
  when we need the detail.
- Write one file per story in `stories/`.

When the stories are told, derive candidates for the core model and take them
into the interview, where I decide: actors become `actor`s, work objects hint at
aggregates, entities or value objects, activities at commands and events.

## Core Model

Read `schemas/core/v1.yaml` before the interview.

- **Scope:** Leave out the user interface. Turn a detail into the rule behind
  it: "the save button is disabled while the title is empty" becomes the
  invariant "a title is required".
- **Identity:** Add no invariant that an id assigned by the system, like a UUID,
  is unused. The uniqueness of an identity from outside, like an ISBN, is an
  invariant. It spans several instances, so it belongs to a DCB or an aggregate
  that contains them all.
- **Entities:** Use an entity inside an aggregate for a part with its own
  identity, never for the aggregate itself.
- **References:** Reuse the schema of an aggregate, entity or value object with
  `$ref` in the
  [reference notation](https://www.esdm.io/reference/reference-notation/), like
  `esdm:domain=library/bounded-context=catalog/entity=copy`. The linter does not
  follow `$ref`: when a whole `state` or `data` is a reference, also declare its
  identifier field locally.
- **Closed schemas:** Use `additionalProperties: false`, with `oneOf` or `allOf`
  `unevaluatedProperties: false`. Add neither next to a `$ref`; to add fields,
  nest the reference in a property of its own.
- **Naming:** Name the elements as in the table. In an aggregate, omit the
  aggregate name from commands and events (`create`, `created` in `order`). A
  DCB has no such context, so keep the subject (`create-order`,
  `order-created`).

| Element                                | English                       | German                    |
| -------------------------------------- | ----------------------------- | ------------------------- |
| Command                                | imperative: `create-x`        | infinitive: `x-erstellen` |
| Event                                  | past tense: `x-created`       | participle: `x-erstellt`  |
| Read model                             | suffix `-view`                | suffix `-ansicht`         |
| Query                                  | prefix `get-`                 | suffix `-ermitteln`       |
| Policy, process manager, event handler | acting noun: `invoice-sender` | `rechnungsversender`      |

## Given-When-Then

Read `schemas/given-when-then/v1.yaml` before you write a feature. Derive the
scenarios from the model:

- **Aggregate and DCB:** the happy path of every command, every case of its
  `constraints`, and a rejection for every invariant. For a DCB, also events its
  `consults` criteria must ignore.
- **Read model:** the effect of every projection, every constraint of a query,
  and the result without events.
- **Process manager:** every reaction, including timers, and every end
  condition.

Take typical flows from the stories. Ask me for missing and edge cases, like
whether repeating a command or deleting something missing is rejected or
succeeds without events.

A rejection can only name an invariant of the unit itself. Write no scenarios
for invariants of value objects and entities, or for missing permissions.

Use concrete, realistic example data. The payload of commands and events and the
parameters and results of queries must match their schemas in the core model;
the linter does not check this.

## Conventions

These apply to all documents.

- **Language:** Derive names from the ubiquitous language. Write names,
  descriptions and rules in the language of the project documentation.
- **Files:** Each bounded context directory has its `bounded-context.esdm.yaml`.
  Write one file per aggregate, DCB, read model and process manager, named after
  it without a type suffix, like `todo-list.esdm.yaml`. It contains the
  commands, events and queries, and the entities of an aggregate. Scenarios go
  next to it into `<name>.feature.esdm.yaml`, entities of DCBs into
  `entities.esdm.yaml` and value objects into `value-objects.esdm.yaml`.
- **Schema comment:** Start each document with `# $schema: <path>`, relative to
  the file, also in multi-document files.

## Checklist

The linter does not check these points.

- **All:** The model follows the [conventions](#conventions) and the project
  layout of the `core` schema. Names of invariants, constraints and scenarios
  are unique within their element.
- **Core:**
  - The model follows [Core Model](#core-model).
  - Every reason to reject a command is an invariant, not a command constraint.
    Permissions are neither, they are the command's `actors`.
  - A rule about a single value is an invariant of its value object or entity
    and is not repeated in the aggregate.
  - Embedded JSON Schemas are valid and every `$ref` points to an existing
    element.
- **Domain Storytelling:** Every sentence has an actor who does something, and
  actors and work objects have the same name in all stories.
- **Given-When-Then:**
  - The scenarios cover what [Given-When-Then](#given-when-then) asks for.
  - Example data matches the schemas of its commands, events and queries.
  - The `given` events are a history the model allows, and a rejected command
    violates only the invariant the scenario names.
