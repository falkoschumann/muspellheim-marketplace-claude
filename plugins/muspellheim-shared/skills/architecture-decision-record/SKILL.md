---
name: architecture-decision-record
description:
  Writes Architecture Decision Records (ADRs) in docs/decisions/ in the MADR
  format, and supersedes outdated ones. Use when an architecture decision is
  made or changed that is costly to reverse and had a serious alternative, or
  when asked to record, justify or look up such a decision. Not for the overview
  of core decisions in the canvas.
---

# Architecture Decision Record

The canvas in `docs/README.md` says what applies, an ADR says why not
differently. ADRs follow [MADR](https://adr.github.io/madr/) and live in
`docs/decisions/`, one file per decision.

## When to Write

Every core decision is in the canvas, in one or two sentences. Propose an
additional ADR only when both apply:

- **Costly to reverse:** A later change would affect several modules, stored
  data or the toolchain.
- **Serious alternative:** Another option was reasonable, and weighing them does
  not fit into one or two sentences.

When in doubt, do not write an ADR. It can follow once someone questions the
decision.

## Workflow

1. Check `docs/decisions/` for an ADR on the same topic.
2. Gather context, options and consequences from the conversation, the canvas
   and the code. Ask me for what is missing, especially the reason for the
   choice, instead of guessing.
3. Propose the ADR based on the [template](assets/adr-template.md). Write the
   file only after my confirmation, with the status `proposed`. My confirmation
   of the text does not accept the decision.
4. Set the status to `accepted` or `rejected` only when I tell you the decision,
   at once if it is already made.
5. When the ADR is accepted, link it from its entry under "Core Decisions" in
   the canvas with the skill `architecture-canvas`. Add the entry if it is
   missing.

## Conventions

- Name the file `NNNN-title-with-dashes.md` with the next free number, like
  `0003-store-todos-as-json.md`.
- Write in the language of the project documentation. Keep the headings of the
  template.
- Replace all placeholders in braces and remove the comments of the template.
- Say briefly why each rejected option was not chosen.
- Revise an ADR freely while it is `proposed`. After that, change only its
  status, typos and links. Keep rejected ADRs.
- When a decision changes, write a new ADR. Once it is accepted, set the status
  of the old one to `superseded by ADR-NNNN` and update the link in the canvas.
- Set `date` to the day of the last status change.
