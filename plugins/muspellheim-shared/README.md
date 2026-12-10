# Muspellheim Shared

[![Build](https://github.com/falkoschumann/muspellheim-marketplace-claude/actions/workflows/build.yml/badge.svg)](https://github.com/falkoschumann/muspellheim-marketplace-claude/actions/workflows/build.yml)
[![Tag](https://img.shields.io/github/v/tag/falkoschumann/muspellheim-marketplace-claude?sort=semver)](https://github.com/falkoschumann/muspellheim-marketplace-claude/tags)

This plugin provides shared hooks and skills for my projects.

## Install

### Via Prompt

```plaintext
/plugin install muspellheim-shared --marketplace falkoschumann/muspellheim-marketplace-claude
```

### Via Terminal

Add marketplace and install plugin:

```terminal
claude plugin marketplace add https://github.com/falkoschumann/muspellheim-marketplace-claude.git
claude plugin install muspellheim-shared
```

Enable and disable plugin:

```terminal
claude plugin disable muspellheim-shared --scope user
claude plugin enable muspellheim-shared --scope project
```

Update plugin:

```terminal
claude plugin marketplace update muspellheim
claude plugin update muspellheim-shared@muspellheim
```

## Usage

Workflow for a backlog item, as far as the item needs it:

1. `architecture-canvas`: Change the architecture, rare after the first release
2. `domain-model`: Model new or changed behavior
3. `implement-slice`: Implement the model slice by slice
4. `verify-system`: Verify optionally, typically before a release

Claude stops after each step, and each step changes only its own artifacts.
Items without behavior change, like refactorings, skip these steps.

Hooks:

- Verify results by running `make check` when a task is finished

Skills, used by Claude when they fit or invoked with
`/muspellheim-shared:<name>`:

- `backlog`: Manage the prioritized task list in `BACKLOG.md` and propose the
  workflow steps an item needs
- `change-request`: Record why a larger change was wanted, accepted or rejected
  in `docs/changes/`
- `architecture-canvas`: Document the architecture with the
  [Architecture Communication Canvas](https://canvas.arc42.org) in
  `docs/README.md`
- `decision-record`: Justify architecture decisions with
  [MADR](https://adr.github.io/madr/) in `docs/decisions/`
- `domain-model`: Model the domain with [ESDM](https://www.esdm.io) in
  `docs/domain/`
- `implement-slice`: Implement the application slice by slice, test-first
- `verify-system`: Verify the implementation against the canvas and the domain
  model in a subagent and write a report to `docs/review/`
- `review-ux`: Review usability as a CPUX-F expert against ISO 9241-110 in a
  subagent and write a report to `docs/review/`
- `changelog`: Add entries for changes noticeable to users to `CHANGELOG.md`
- `commit-changes`: Commit with a Conventional Commits message, on `main` only
  after approval

Agents, used by Claude when you ask for them:

- `slice-implementer`: Implement one slice with `implement-slice` in an isolated
  git worktree and commit it on the worktree's branch for you to merge

Skills invoked only by you:

- `release-version`: Release a version in `CHANGELOG.md`

Guidelines, used by Claude in the background:

- `architecture-guidelines`: Functional core, imperative shell architecture
- `test-guidelines`: Conventions for automated tests
- `ui-guidelines`: Minimum usability requirements for user interfaces
