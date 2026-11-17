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

Hooks:

- Verify results by running `make check` when a task is finished

Skills, used by Claude when they fit or invoked with
`/muspellheim-shared:<name>`:

- `manage-backlog`: Manage the prioritized task list in `BACKLOG.md`
- `plan-task`: Present a solution proposal and wait for confirmation before
  working on a task
- `model-domain`: Model the domain with [ESDM](https://www.esdm.io)
- `implement-slice`: Implement the application slice by slice, test-first
- `review-ux`: Review usability against ISO 9241-110
- `update-changelog`: Add entries for changes noticeable to users to
  `CHANGELOG.md`
- `commit-changes`: Propose a Conventional Commits message and commit only after
  approval

Skills invoked only by you:

- `release-version`: Release a version in `CHANGELOG.md`

Guidelines, used by Claude in the background:

- `architecture-guidelines`: Functional core, imperative shell architecture
- `test-guidelines`: Conventions for automated tests
- `ui-guidelines`: Minimum usability requirements for user interfaces
