---
name: backlog
description:
  Maintain the backlog in BACKLOG.md, a prioritized Markdown task list. Use when
  adding, rewording, reordering, completing or deleting backlog items, when
  starting work on a backlog item, or when asked about the backlog.
---

The backlog is the file `BACKLOG.md` in the project root. Its items form a
single GitHub Flavored Markdown task list under `## Tasks`. Create a missing
backlog from [assets/backlog-template.md](assets/backlog-template.md); the
template defines the item format with a leading category.

## Changes

- List order is priority: higher up means more important.
- Start each item with a category as the template describes, and reuse the
  categories already in the backlog. Take domain topics from the bounded
  contexts of the domain model. Use `Functionality` only when no domain topic
  fits or for cross-cutting functions, like export or settings.
- Write in the language of the existing project documentation, including
  categories and the template's text.
- Keep the description short, like a title. When the reason for an item is not
  obvious, or it needs scope, attachments or open questions, propose a change
  request with the skill `change-request` and link it from the item.
- Mark completed items as `[x]` and leave them in place until I clean up the
  backlog. Deleting an item keeps its change request.
- Propose new, reworded, reordered or deleted items when they are necessary or
  useful, with a short reason. Apply them only after my confirmation.

## Working on an Item

An item can span these steps, in this order:

1. `architecture-canvas`: only when the item changes the architecture, like a
   new technology, module or quality requirement. Rare after the first release.
2. `domain-model`: when the item needs new or changed behavior in the domain
   model.
3. `implement-slice`: one slice at a time, for every command, query or reaction
   the item needs.
4. `verify-system`: optional, because it takes long; typically before a release
   or when I ask for it.

Before you start, propose which steps the item needs and why, and wait for my
confirmation. Skip the steps whose sources are already up to date.

Run one step at a time; each slice is a step of its own. After each step, stop:
summarize the result, propose the next step and wait for my go, even when I
confirmed the whole plan before.

An item that changes no behavior, like a refactoring, a dependency update or a
build change, needs none of these steps. Propose the approach briefly, keep the
tests green and finish with `commit-changes`. When it changes the module
structure, update the canvas with step 1 as well.
