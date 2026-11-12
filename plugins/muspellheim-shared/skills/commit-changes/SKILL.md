---
name: commit-changes
description:
  Propose a Conventional Commits message for finished changes and commit only
  after explicit approval. Use when a change is finished, when proposing a
  commit message, or when asked to commit.
---

Do not commit on your own. Approving a step of the work is not an approval to
commit.

## Workflow

1. Summarize the changes briefly.
2. When the changes are noticeable to users, use the skill `update-changelog`,
   so the entry is part of the same commit.
3. Propose a commit message and wait for my explicit approval.
4. Commit only after the approval.

## Format

Use Conventional Commits (`<type>[optional scope]: <description>`) with the
types `feat`, `fix`, `build`, `chore`, `ci`, `docs`, `style`, `refactor`,
`perf`, `test` and `ai`. Mark a breaking change with a `BREAKING CHANGE:`
footer.
