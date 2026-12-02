---
name: change-request
description:
    Write change requests in docs/changes/ that record the business decision on
    a larger change, why and when it was wanted, and whether it was accepted or
    rejected. Use when the reason for a backlog item is not obvious or its
    decision not trivial, or when asked to record or look up why a feature was
    wanted or rejected. Not for technical decisions or for specifying behavior.
---

A change request (CR) is the business counterpart of an Architecture Decision
Record: it records why a larger change was wanted, when, and why it was accepted
or rejected. It stays after the change is done or the backlog item is deleted.

A CR is not a specification. What the system does is decided by the domain model
in `docs/domain/` and the canvas in `docs/README.md`; technical decisions are
ADRs written with the skill `decision-record`. Write the CR in the words of
users and the domain, without commands, events, scenarios or technologies.

## When to Write a CR

Write a CR for a change whose reason is not obvious or whose decision is not
trivial: when it is unclear whether or in which scope it is wanted, when it
changes how users work, or when it is rejected. Skip changes whose reason is
evident from the backlog item itself.

## Template

Build a new CR from [assets/change-template.md](assets/change-template.md).
**Replace each blockquote with the content it asks for.** Keep everything
outside the blockquotes. The finished CR contains no blockquotes from the
template.

## Files

- Each CR is a folder `docs/changes/NNNN-title-with-dashes/`: the next free
  four-digit number, then the title in lowercase with dashes, like
  `0007-archive-todos/`. The CR itself is the `README.md` in the folder.
- Put attachments like screenshots, mockups or documents into the same folder
  with descriptive names, and embed or link them relatively, like
  `![Current list](current-list.png)`. Link documents that live elsewhere
  instead of copying them.
- Link the CR from its backlog item, like
  `- [ ] Archive todos ([CR 0007](docs/changes/0007-archive-todos/))`.
- Write in the language of the existing project documentation.

## Status

- `proposed` while the change is open, `accepted` once I decide to do it,
  `rejected` when I decide against it, with the reason under "Decision".
- Do not rewrite an accepted or rejected CR, except for typos and links. When
  the wish changes, write a new CR and set the status of the old one to
  `superseded by NNNN`, linked to the new one.
- Set `date` to the day of the last status change. Whether and when the change
  was implemented is told by the changelog and Git, not by the CR.

## Procedure

1. Check `docs/changes/` for a CR on the same topic. Supersede it instead of
   writing a second one.
2. Gather problem, goal and scope from the conversation, the backlog item and
   attachments I provide. Ask me for what is missing instead of guessing,
   especially the reason.
3. Propose the CR with status `proposed`. Write it only after my confirmation,
   and link it from the backlog item with the skill `backlog`.
4. When I decide, set the status and fill in "Decision". Remove "Open Questions"
   then; record what stays unclear in "Decision".
