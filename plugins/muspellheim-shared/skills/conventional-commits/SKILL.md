---
name: conventional-commits
description:
    Commit finished changes with a Conventional Commits message, on main only
    after my explicit approval, on other branches like worktrees on your own.
    Use when a change is finished, when proposing a commit message, or when
    asked to commit.
---

On `main`, do not commit on your own: approving a step of the work is not an
approval to commit. On any other branch, like in a worktree, finish the work
with a commit; my approval happens when I review the merge into `main`.

## Workflow

1. Summarize the changes briefly.
2. When the changes are noticeable to users, use the skill `changelog`, so the
   entry is part of the same commit.
3. On `main`, propose a commit message and commit only after my explicit
   approval. On any other branch, commit right away.

## Format

Use Conventional Commits (`<type>[optional scope]: <description>`) with the
types `feat`, `fix`, `build`, `chore`, `ci`, `docs`, `style`, `refactor`,
`perf`, `test` and `ai`. Mark a breaking change with a `BREAKING CHANGE:`
footer.
