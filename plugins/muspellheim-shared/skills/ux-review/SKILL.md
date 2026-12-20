---
name: ux-review
description:
  Reviews the user interface of a running system against UX best practices and
  accessibility, using the domain stories in `docs/domain/` as script. Use to
  review or check UX, UI, usability or accessibility, to find usability
  problems, or to check a UI after a change. Reports prioritized findings, does
  not change code.
---

# UX Review

Review the UI of the running system with the domain stories in `docs/domain/` as
script. Do not change code, canvas or model during the review.

## Workflow

As part of the `system-review` skill, do not ask me and do not wait for
decisions. Instead:

- Without stories, derive the tasks from the commands and queries and report it.
- If no browser tool is available, drive a headless browser with a script, e.g.
  with Playwright installed outside the project. Only if that fails too, review
  the code alone and mark the findings as not verified.
- Never change or delete existing data. Use a fresh browser profile or test
  data, otherwise report the task as not checked.
- Return the findings to the system review and skip step 7.

1. Read the [ACC](https://canvas.arc42.org) in `docs/README.md`, the domain
   model including the domain stories and the UI code.
2. Select the `to-be` stories to review, or the part of the UI I ask for. If
   there are no stories, suggest creating some with the `domain-model` skill and
   wait for my decision. Without stories, derive the tasks from the commands and
   queries.
3. Start the system and open it with a browser tool. If that is not possible,
   ask me whether a review of the code alone is enough. Ask me before you change
   or delete existing data.
4. Walk through every task with the mouse, with the keyboard only and in a
   viewport of 320 px width. Try also what the stories leave out, e.g. empty
   states, invalid input, long text, cancel and reload.
5. Check the UI against the interaction principles of ISO 9241-110 and WCAG 2.2
   level AA. Measure instead of estimating, e.g. contrast, with
   [axe-core](https://github.com/dequelabs/axe-core) if it is available.
6. Report the findings as a table, most severe first, and wait for my decision:

   | #   | Severity | Finding and effect on the user | Where | Principle | Proposal |
   | --- | -------- | ------------------------------ | ----- | --------- | -------- |
   - **Critical:** Users cannot complete the task or lose data for good.
   - **Major:** Users complete the task only with detours or errors.
   - **Minor:** Users are slowed down or irritated.

7. Propose to hand over the accepted findings: changed behavior of the domain to
   the `domain-model` skill, quality goals and accepted risks to the
   `architecture-canvas` skill, changes to the UI only to the `implement-system`
   skill.
8. Verify the review against the [checklist](#checklist) before you finish.

## Checklist

- [ ] Every finding was reproduced in the browser or is marked as not verified.
- [ ] Findings that contradict the canvas, the model or a specification they
      refer to name the contradiction.
- [ ] The report names what was not checked.
- [ ] Test data is removed and the system you started is stopped.
