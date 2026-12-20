---
name: change-request
description:
  Writes change requests (CRs) in docs/changes/ with the reason, scope, solution
  idea and attachments of a larger change, and supersedes outdated ones. Use
  when a task is too large for a backlog item, or when asked to record or look
  up why a change was wanted, accepted or rejected. Not for specifying behavior
  or for architecture decisions.
---

# Change Request

The backlog says what is to be done, a change request (CR) says why and roughly
how. CRs live in `docs/changes/`, one folder per change.

## When to Write

Propose a CR when a task does not fit into a short backlog item, because its
reason, scope or solution needs explanation or attachments. When in doubt, a
backlog item is enough.

A CR is not a specification: behavior belongs in the domain model, costly
technical decisions in an ADR with the skill `architecture-decision-record`.

## Workflow

1. Check `docs/changes/` for a CR on the same topic.
2. Gather problem, goal, scope and solution idea from the conversation, the
   backlog and my attachments. Ask me for what is missing, especially the
   reason, instead of guessing.
3. Propose the CR based on the [template](assets/change-template.md). Write it
   only after my confirmation, with the status `proposed`, and link it from its
   backlog item with the skill `backlog`. My confirmation of the text does not
   accept the change.
4. Set the status to `accepted` or `rejected` only when I tell you the decision,
   at once if it is already made, and record the reason.
5. When the CR is accepted, propose backlog items that each bring a benefit to
   users on their own. With the skill `backlog`, replace the original item with
   them in its place, each linking the CR. When it is rejected, remove the item.

## Conventions

- Name the folder `NNNN-title-with-dashes/` with the next free number, like
  `0007-archive-todos/`. The CR is its `README.md`.
- Put attachments like screenshots next to it, with descriptive names and
  relative links.
- Write in the language of the project documentation. Keep the headings of the
  template.
- Replace all placeholders in braces and remove the comments of the template.
- Revise a CR freely while it is `proposed`. After that, change only its status,
  typos and links. Keep rejected CRs.
- When an accepted change is revised, write a new CR. Once it is accepted, set
  the status of the old one to `superseded by CR-NNNN`.
- Set `date` to the day of the last status change.
