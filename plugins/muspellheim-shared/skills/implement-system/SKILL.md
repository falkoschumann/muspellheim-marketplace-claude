---
name: implement-system
description:
  Implements the system described by the Architecture Communication Canvas in
  `docs/README.md` and the ESDM domain model in `docs/domain/`, test-driven and
  slice by slice. Use for any change to the code, e.g. to implement, continue,
  extend, fix or refactor the system, to add a slice for a command or query, or
  to bring code in line with canvas and model.
---

# Implement System

Implement the system with me test-driven, one vertical slice at a time. The
[ACC](https://canvas.arc42.org) in `docs/README.md` defines how to build it, the
[ESDM](https://www.esdm.io) model in `docs/domain/` defines what to build.

## Workflow

Specification and implementation are committed separately with the
`commit-changes` skill, so that I can review each of them. Before every slice,
fix or refactoring, check with `git status` that there are no uncommitted
changes. If there are any, stop, show them to me and propose a commit. Only when
you continue an unfinished slice, its code may be uncommitted.

When a task needs new or changed behavior, or the model or the canvas turns out
to be incomplete or wrong, stop and propose a change. Update the model with the
`domain-model` skill and the canvas with the `architecture-canvas` skill, only
after my confirmation. Continue with tests and code only when the change is
committed, without the code of an unfinished slice.

For a fix, start with a failing test. For a refactoring, keep all tests green.
Skip step 6 in both cases and step 7 for a refactoring.

Before the first release, change persisted schemas directly instead of writing
migrations. Tell me when existing development data no longer fits, and do not
change or delete it unasked.

1. Read the canvas and the domain model including the Given-When-Then scenarios
   (`*.feature.esdm.yaml`). If there are no scenarios, suggest creating some
   with the domain-model skill and wait for my decision.
2. Check if the tools needed to build, test and run the system are installed.
   The canvas names them. If one of them is missing, suggest installing it and
   stop.
3. Read the matching language reference, like
   [TypeScript](references/typescript.md). Read the files it links only when the
   current slice, fix or refactoring needs them. Without a reference, use the
   idiomatic equivalents. If the canvas contradicts, prefer the canvas.
4. Read the existing code, if any. When code, canvas or model contradict each
   other, tell me all contradictions and wait for my decision. When existing
   code deviates from the language reference, keep its patterns and tell me.
5. If there is no code yet, propose a walking skeleton as the canvas describes
   it, with one passing test. Before you create any files, ask me to confirm.
6. Propose the slices that are still open, in a sensible order. A slice is one
   command, one query, one process manager, one policy or one event handler of
   the model with its scenarios, cut through all components involved of the
   canvas. Without scenarios, derive the tests from the rules in the model. Ask
   me to confirm the order.
7. Implement one slice in Red-Green-Refactor cycles:
   1. Write one failing test, derived from the next Given-When-Then scenario or
      from an invariant of an entity or value object. Run it and see it fail for
      the right reason.
   2. Write the minimal code to make it pass. Run all tests.
   3. Refactor code and tests while all tests stay green.
   4. Repeat until all scenarios of the slice pass, the invariants of its
      entities and value objects are tested and the slice works through all
      components involved.
8. When the slice is done, verify it against the [checklist](#checklist), show
   me a short summary and propose a commit. Continue with the next slice only
   after the commit.
9. When all slices are done, recommend a review with the `system-review` skill.
   Do not start it yourself and do not offer it after single slices.

## Checklist

- [ ] Every Given-When-Then scenario of the slice has exactly one test, named
      after the scenario.
- [ ] Every invariant of an entity or value object the slice adds, changes or
      uses for the first time has at least one unit test that fails when the
      rule is removed. The test is named after the invariant. Several cases
      share the name as prefix or as group. Tests of schema rules, which have no
      name in the model, describe the case instead.
- [ ] Tests show arrange, act and assert as blocks separated by blank lines,
      without comments naming them. The call under test is not inside the
      assertion. Omit arrange if there is nothing to prepare.
- [ ] All tests and checks pass.
- [ ] Code uses the ubiquitous language and the names from the model.
- [ ] Code follows the canvas: quality requirements, core decisions, components
      and technologies.
- [ ] Canvas and model are consistent with the code.
