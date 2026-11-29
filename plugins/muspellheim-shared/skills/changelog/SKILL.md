---
name: changelog
description:
    Add entries for changes noticeable to users to CHANGELOG.md under
    [Unreleased], following Keep a Changelog. Use whenever a feature, fix or
    other change with an effect for users is made, proposed for a commit or
    finished, or when asked to update the changelog. Not for releasing a
    version.
---

The changelog is the file `CHANGELOG.md` in the project root. It follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and versions follow
[Semantic Versioning](https://semver.org/). Create the file with this format if
it does not exist.

## Format

```markdown
# Changelog

All notable changes to this project will be documented in this file.

## [Unreleased]

### Added

- New feature visible to users.

## [1.0.0] - 2026-01-31

### Fixed

- Bug users noticed.
```

## Entries

- Write for the users of the project: describe noticeable changes and their
  effect, not commits or implementation details.
- Add an entry under `## [Unreleased]` in the same step as the change itself.
- Group entries under the categories `Added`, `Changed`, `Deprecated`,
  `Removed`, `Fixed` and `Security`, in this order. Omit empty categories.
- Derive entries from the commit types: `feat` becomes `Added` or `Changed`,
  `fix` becomes `Fixed`. Changes without effect for users, like `refactor`,
  `style`, `test`, `ci`, `chore` and `ai`, get no entry.
- Start an entry for a breaking change with `⚠️ **BREAKING:**` and list it first
  in its category.
- Do not change entries of released versions.
- Do not release a version. That is done only on request with the skill
  `release-version`.
