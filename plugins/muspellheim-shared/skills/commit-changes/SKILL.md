---
name: commit-changes
description:
  Commits finished changes with a Conventional Commits message, on main only
  after my explicit approval, on other branches like worktrees on its own. Use
  when a change is finished, when proposing a commit message, or when asked to
  commit.
---

# Commit Changes

On `main`, do not commit on your own, always wait for my approval. On any other
branch, like in a worktree, finish the work with a commit; my approval happens
when I review the merge into `main`.

## Workflow

1. When the changes are noticeable to users, use the skill `changelog`, so the
   entry is part of the same commit.
2. Run a full build like `make` and fix errors before you continue.
3. Summarize the changes briefly and propose a commit message. On `main`, wait
   for my approval.
4. Commit only the files of this change and leave other changes, including
   already staged ones, untouched.

## Conventions

Use Conventional Commits (`<type>[optional scope]: <description>`) with the
types `feat`, `fix`, `build`, `chore`, `ci`, `docs`, `style`, `refactor`,
`perf`, `test`, `ai`, and others. Mark a breaking change with a
`BREAKING CHANGE:` footer.
