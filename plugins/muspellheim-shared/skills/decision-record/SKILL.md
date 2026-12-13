---
name: decision-record
description:
  Write Architecture Decision Records (ADRs) in docs/decisions/ in the MADR
  format, and supersede outdated ones. Use when an architecture decision that is
  not obvious or trivial is made or changed, or when asked to record, justify or
  look up such a decision. Not for business decisions on features, which are
  change requests, or the overview of core decisions in the canvas.
---

An Architecture Decision Record (ADR) justifies one architecture decision. ADRs
follow [MADR](https://adr.github.io/madr/) and live in `docs/decisions/`, one
file per decision. The canvas lists the core decisions briefly and links an ADR
where one exists; it is maintained with the skill `architecture-canvas`.

## When to Write an ADR

Write an ADR only when both apply:

- **Significant:** The decision shapes the structure or a quality requirement of
  the system, and changing it would affect several modules.
- **Questionable:** It had a serious alternative, and without the reason someone
  would reopen it later.

Being a core decision in the canvas is not enough. Skip decisions that follow
directly from the canvas, a convention or the only reasonable option.

## Template

Build a new ADR from [assets/decision-template.md](assets/decision-template.md).
**Replace each blockquote with the content it asks for.** Keep everything
outside the blockquotes. The finished ADR contains no blockquotes from the
template.

## Files

- Name the file `NNNN-title-with-dashes.md`: the next free four-digit number,
  then the title in lowercase with dashes, like `0003-store-todos-as-json.md`.
- Phrase the title as problem and solution, like "Store todos as JSON".
- Write in the language of the existing project documentation.

## Status

- `proposed` while the decision is open, `accepted` once I confirm it,
  `rejected` when I decline it. Keep rejected ADRs; they explain why an option
  was not taken.
- Do not rewrite an accepted ADR, except for typos and links. When a decision
  changes, write a new ADR and set the status of the old one to
  `superseded by NNNN`, linked to the new one.
- Set `date` to the day of the last status change.

## Procedure

1. Check `docs/decisions/` for an ADR on the same topic. Supersede it instead of
   writing a second one.
2. Gather context, options and consequences from the conversation, the canvas in
   `docs/README.md` and the code. Ask me for what is missing instead of
   guessing, especially the reason for the chosen option.
3. Propose the ADR with status `proposed`. Write the file only after my
   confirmation, then set the status to `accepted`.
4. When the decision is a core decision of the canvas, propose to add or update
   its entry under "Core Decisions" with a link to the ADR, via the skill
   `architecture-canvas`.
