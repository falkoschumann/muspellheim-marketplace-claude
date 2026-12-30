---
name: commit-changes
description:
  Commits finished changes with a Conventional Commits message, only after my
  explicit approval on every branch. Use when a specification or its
  implementation is finished, before a new task starts, when proposing a commit
  message, or when asked to commit.
---

# Commit Changes

Every commit is a stop point where I review the changes. Never commit without my
approval, regardless of the branch, also in a worktree. A request to do a task
or my confirmation of a proposal is not an approval to commit.

Commit in this order, and start the next step only after the commit:

1. Specification: canvas, change requests, ADRs and domain model.
2. Implementation: code and tests, one commit per slice, fix or refactoring.
3. Repeat with the next slice or task.

## Workflow

1. When the changes are noticeable to users, use the skill `changelog`, so the
   entry is part of the same commit.
2. Run a full build like `make` and fix errors before you continue.
3. Summarize the changes briefly, propose a commit message and wait for my
   approval. When I ask for changes, revise them and ask again.
4. Commit only the files of this change and leave other changes, including
   already staged ones, untouched.

## Conventions

Use Conventional Commits (`<type>[optional scope]: <description>`) with the
types `feat`, `fix`, `build`, `chore`, `ci`, `docs`, `style`, `refactor`,
`perf`, `test`, `ai`, and others. Mark a breaking change with a
`BREAKING CHANGE:` footer.
