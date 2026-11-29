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

Workflow for a backlog entry, as far as the entry needs it:

1. `architecture-communication-canvas`: Change the architecture, rare after the
   first release
2. `domain-driven-design`: Model new or changed behavior
3. `implement-slice`: Implement the model slice by slice
4. `verify-application`: Verify on request, typically before a release

Entries without behavior change, like refactorings, skip these steps.

Hooks:

- Verify results by running `make check` when a task is finished

Skills, used by Claude when they fit or invoked with
`/muspellheim-shared:<name>`:

- `manage-backlog`: Manage the prioritized task list in `BACKLOG.md` and propose
  the workflow steps an entry needs
- `architecture-communication-canvas`: Document the architecture with the
  [Architecture Communication Canvas](https://canvas.arc42.org) in
  `docs/README.md`
- `domain-driven-design`: Model the domain with [ESDM](https://www.esdm.io) in
  `docs/domain/`
- `implement-slice`: Implement the application slice by slice, test-first
- `verify-application`: Verify the implementation against the canvas and the
  domain model and report findings with evidence
- `review-ux`: Review usability as a CPUX-F expert against ISO 9241-110
- `changelog`: Add entries for changes noticeable to users to `CHANGELOG.md`
- `conventional-commits`: Commit with a Conventional Commits message, on `main`
  only after approval

Skills invoked only by you:

- `release-version`: Release a version in `CHANGELOG.md`

Guidelines, used by Claude in the background:

- `architecture-guidelines`: Functional core, imperative shell architecture
- `test-guidelines`: Conventions for automated tests
- `ui-guidelines`: Minimum usability requirements for user interfaces
