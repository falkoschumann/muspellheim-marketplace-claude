---
name: manage-backlog
description:
    Maintain the backlog in BACKLOG.md, a prioritized Markdown task list. Use
    when adding, rewording, reordering, completing or deleting backlog items,
    when starting work on a backlog item, or when asked about the backlog.
---

The backlog is the file `BACKLOG.md` in the project root. It contains a single
GitHub Flavored Markdown task list.

## Format

```markdown
- [ ] Open task
- [x] Completed task
```

## Changes

- List order is priority: higher up means more important.
- Mark completed entries as `[x]` and leave them in place.
- Propose new, reworded, reordered or deleted entries when they are necessary or
  useful, with a short reason. Apply them only after my confirmation.

## Working on an Entry

An entry can span these steps, in this order:

1. `architecture-communication-canvas`: only when the entry changes the
   architecture, like a new technology, module or quality requirement. Rare
   after the first release.
2. `domain-driven-design`: when the entry needs new or changed behavior in the
   domain model.
3. `implement-slice`: one slice at a time, for every command, query or reaction
   the entry needs.
4. `verify-application`: only when I ask for it, typically before a release.

Before you start, propose which steps the entry needs and why, and wait for my
confirmation. Skip the steps whose sources are already up to date.

An entry that changes no behavior, like a refactoring, a dependency update or a
build change, needs none of these steps. Propose the approach briefly, keep the
tests green and finish with `conventional-commits`. When it changes the module
structure, update the canvas with step 1 as well.
