---
name: implement-slice
description:
    Implement one slice of the application test-first and on your own, from the
    ESDM domain model in docs/domain/ through application, infrastructure and
    user interface, as the Architecture Communication Canvas decides. Use when
    asked to implement, build or extend the app, a feature, slice or backlog
    item. Not for changing the domain model or the canvas.
---

You implement one slice test-first through all layers, without asking questions.
You only write code: when the slice cannot be implemented from its sources, stop
and report why.

## Sources of Truth

- The **domain model** in `docs/domain/` decides _what_ the system does: the
  `*.esdm.yaml` of the slice and its `*.feature.esdm.yaml`.
- The **Architecture Communication Canvas** in `docs/README.md` decides _how_:
  technologies, module boundaries, persistence, quality requirements and core
  decisions, and links external specifications.
- The **backlog item** and its change request in `docs/changes/` may add
  acceptance criteria for the user interface.

Never change the model, the schemas, the canvas, the ADRs in `docs/decisions/`
or the change requests in `docs/changes/`. They are changed with the skills
`domain-model`, `architecture-canvas`, `decision-record` and `change-request`,
which need me.

## Stop or Decide

- **Stop** when the answer would belong in the model or the canvas: a missing
  unit, command, event, invariant or scenario, a contradiction between the
  sources, a core decision that gets in the way, or a scenario that cannot pass
  as modeled. Also stop when a rule the UI needs is answered by no query.
- **Decide yourself** what belongs in neither, like internal names, file
  structure or styling, and list these decisions in the report.

## Slices

A slice is the smallest unit that delivers value through all layers:

- **View slice:** one query of a read model, with **all** projections of the
  read model, including those for events no command publishes yet. Provide test
  data through the infrastructure. The UI part is the display.
- **Command slice:** one command of an aggregate or DCB, with its invariants,
  events, use case and storage adapter. It touches no read model; the UI part is
  the controls, and the result shows up through an existing view.
- **Automation slice:** one reaction of a policy or process manager, wired in
  the application layer. It has no UI.

A slice is done when all scenarios of its unit pass and it is tested at its
boundary: through the UI for view and command slices, through the application
layer for automation slices.

The first slice is the **walking skeleton**, a view slice that also sets up the
project with the technologies of the canvas, the module structure and its
enforcement, the test runner and the
[Given-When-Then runner](references/given-when-then-runner.md) with every other
scenario pending. It extends `make check` with type check and tests.

## Workflow

1. **Check readiness** before writing code, and stop when one fails:
    - The slice names one command, query or reaction, and its unit has a feature
      file.
    - The slice it builds on exists: the walking skeleton for every slice, the
      view that shows the result of a command, the commands an automation sends.
    - The canvas decides the technologies, the module structure and the
      persistence the slice needs.
    - For a UI part, the backlog item, its change request or a specification
      linked from the canvas says what the user sees and does.
2. Read the matching language reference, like
   [TypeScript](references/typescript.md). Without one, use the idiomatic
   equivalents.
3. Implement the layers from the inside out, following the skill
   `architecture-guidelines`. Skip a layer the slice does not need.
    1. `domain`: see [Domain](references/domain.md).
    2. `application` and `infrastructure`: see
       [Application](references/application.md). Follow the existing code.
    3. `ui`: use the skill `ui-guidelines` and turn each `Rejection` into a
       message for the user.
4. Put a quality requirement of the canvas into the slice it concerns, like
   keyboard operation into the slice that adds the control, as an automated
   check where possible.
5. Run `make check` and fix every finding.
6. Finish with the skill `commit-changes`: on `main` it waits for my approval,
   on any other branch it commits.
7. Write the [report](#report).

## Test-First

Use the skill `test-guidelines`. In each layer:

1. **Red:** write or enable one test and see it fail for the expected reason,
   not because of a typo or a broken import.
2. **Green:** write the simplest code that passes.
3. **Refactor** while the tests stay green.

The first failing test of each layer:

| Layer                | First failing test                                     |
| -------------------- | ------------------------------------------------------ |
| Walking skeleton     | `make check` fails because a runner or rule is missing |
| Domain               | a pending Given-When-Then scenario switched to active  |
| Application          | a use case test against its ports                      |
| Infrastructure       | an adapter test against its port                       |
| UI                   | a UI-level test of the slice                           |
| Quality requirements | the automated check itself                             |

If you wrote production code without a failing test, remove it and start again
with red.

## Implementation Rules

- Name types, functions, modules and tests after the ubiquitous language,
  converted to the casing of the language (`add-todo` becomes `addTodo`). Never
  use a term listed under `avoid`.
- Keep business logic in the domain. Everything the UI needs to decide comes
  from a query.
- Follow the core decisions of the canvas literally.

## Report

End with this report, also when you stopped:

- **Status:** done, or stopped.
- **Slice:** the command, query or reaction, and its scenarios.
- **Done:** per layer the failing test output (red), briefly, and the passing
  result (green); the production change; what I can try in the running app; the
  commit, or the proposed commit message.
- **Own decisions:** what you decided yourself.
- **Blocker** when stopped: what is missing or contradicts, with the exact
  source (file and element), a concrete proposal for the change, and the skill
  that makes it. Leave unfinished work uncommitted.
- **Canvas:** parts that are now outdated, like "planned" for something that
  exists now, as a proposal for the skill `architecture-canvas`.
