---
name: system-review
description:
  Reviews whether the Architecture Communication Canvas in `docs/README.md`, the
  ESDM domain model in `docs/domain/` and the code fit together, including a UX
  review if there is a UI. Use to review the whole system, e.g. when all slices
  are implemented, or to find contradictions between canvas, model and code.
  Reports prioritized findings, does not change anything.
context: fork
background: false
---

# System Review

Review whether canvas, domain model and code fit together and whether the UI is
usable. Scope, if given: $ARGUMENTS

You run as a subagent: do not ask questions, report what you could not check. Do
not change code, canvas or model.

## Workflow

1. Read the [ACC](https://canvas.arc42.org) in `docs/README.md`, the
   [ESDM](https://www.esdm.io) model in `docs/domain/`, the code and the tests.
2. Run the checks and tests of the project, e.g. `make check`.
3. Compare in both directions:
   - **Model and code:** Commands, queries, events, rules, schemas and names
     match. The code contains no domain behavior that the model lacks.
   - **Scenarios and tests:** Every Given-When-Then scenario has exactly one
     test, named after it, and every test named like a scenario has one in the
     model. Given, When and Then match in content: same events in the same
     order, same action and same outcome. Shared test data and checking the
     stored state instead of the events are not findings.
   - **Invariants and tests:** Every invariant of an entity or value object has
     a unit test named after it that checks the rule in content, and every test
     named like an invariant has one in the model.
   - **Canvas and code:** Components, direction of dependencies, technologies
     and core decisions match. Code, a test or a measurement backs every quality
     requirement.
   - **ADRs, canvas and code:** Canvas and code follow every accepted ADR in
     `docs/decisions/`, if any, and its core decision links to it. Proposed,
     rejected and superseded ADRs are not presented as current decisions.
   - **Canvas and model:** Core functions, terms and bounded contexts match. A
     more abstract wording in the canvas is not a finding.
   - **Stories and UI:** Every supported step of a `to-be` story can be done.
4. Check the results against the checklists of
   [architecture-canvas](../architecture-canvas/SKILL.md),
   [domain-model](../domain-model/SKILL.md) and
   [implement-system](../implement-system/SKILL.md).
5. If there is a UI, review it with the `ux-review` skill and take over its
   findings.
6. Try to refute every finding at the cited places and drop what does not hold.
   Merge findings with the same cause. What the canvas accepts as decision or
   risk is not a finding.
7. Verify the review against the [checklist](#checklist) and return the report.

## Report

Write everything in the language of the canvas:

1. **Verdict** in one to three sentences.
2. **Findings**, most severe first. No findings is a valid result.

   | #   | Severity | Finding and effect | Where | Recommendation | Skill |
   | --- | -------- | ------------------ | ----- | -------------- | ----- |
   - **Critical:** The system violates a rule of the model, or users, including
     those with keyboard only or assistive technology, cannot complete a task or
     lose data for good.
   - **Major:** Canvas, model and code contradict each other or have gaps, or
     users complete a task only with detours or errors.
   - **Minor:** Only names or wording differ, or users are slowed down.

   Rate rare cases one level lower. Where names all sides of a contradiction as
   `file:line`. If it is open which side is right, say so and recommend one.
   Skill is who fixes it: `architecture-canvas`, `architecture-decision-record`,
   `domain-model` or `implement-system`.

3. **Checked without findings**, in short.
4. **Not checked**, and why.

## Checklist

- [ ] Every comparison and the UX review are done or listed as not checked.
- [ ] Every finding was verified at the cited places.
- [ ] `git status` shows the same as before, test data is removed and everything
      you started is stopped.
