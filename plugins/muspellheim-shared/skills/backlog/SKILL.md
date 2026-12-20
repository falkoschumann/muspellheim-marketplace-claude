---
name: backlog
description:
  Maintains BACKLOG.md, an informal, prioritized list of tasks as a reminder.
  Use when asked to note, change, reorder, complete or remove a task, when asked
  what is open, or when a task from the list is finished.
---

# Backlog

The backlog is the file `BACKLOG.md` in the project root, an informal list of
tasks as a reminder. Create it if it does not exist, with the introductory
sentence in the language of the project documentation:

```markdown
# Backlog

The order reflects priority: higher up means more important.

- [ ] Open task
- [x] Completed task
```

## Conventions

- Keep a task short, usually one line, in the language of the project
  documentation.
- When a task does not fit into a short item, propose a change request with the
  skill `change-request` and link it, like
  `- [ ] Archive todos ([CR-0007](docs/changes/0007-archive-todos/README.md))`.
- List order is priority: higher up means more important. Add new tasks at the
  end and keep the order, unless I ask otherwise.
- Apply what I ask for directly. Suggest your own ideas for tasks and add them
  only after my confirmation.
- Mark a finished task as `[x]` in the same commit as the change itself.
- Leave completed tasks in the list, the skill `release-version` removes them.
- A task is only a reminder. Do not start working on it until I ask for it.
