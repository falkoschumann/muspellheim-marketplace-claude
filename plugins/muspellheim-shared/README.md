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
3. `implement-system`: Implement the model slice by slice, test-driven
4. `system-review`: Review optionally, typically when all slices are done

Every commit is a stop point: Claude proposes it, you review and approve it, on
every branch. Specification and implementation are committed separately:
specify, commit, implement, commit, repeat with the next slice or item.

Each step changes only its own artifacts. Items without behavior change, like
refactorings, skip steps 1 and 2.

Hooks:

- Run `make check` when Claude finishes a task and let Claude fix failures

Skills, used by Claude when they fit or invoked with
`/muspellheim-shared:<name>`:

- `backlog`: Maintain the prioritized task list in `BACKLOG.md`
- `change-request`: Record why a larger change was wanted, accepted or rejected
  in `docs/changes/`
- `architecture-canvas`: Document the architecture with the
  [Architecture Communication Canvas](https://canvas.arc42.org) in
  `docs/README.md` and render it as HTML presentation
- `architecture-decision-record`: Justify architecture decisions that are costly
  to reverse with [MADR](https://adr.github.io/madr/) in `docs/decisions/`
- `domain-model`: Model the domain with [ESDM](https://www.esdm.io) in
  `docs/domain/`
- `implement-system`: Implement canvas and domain model test-driven, slice by
  slice
- `system-review`: Review in a subagent whether canvas, domain model and code
  fit together, including a UX review
- `ux-review`: Review the running UI against ISO 9241-110 and WCAG 2.2 with the
  domain stories as script
- `changelog`: Add entries for changes noticeable to users to `CHANGELOG.md`
- `commit-changes`: Commit with a Conventional Commits message, only after
  approval

Skills invoked only by you:

- `release-version`: Release a version in `CHANGELOG.md`
