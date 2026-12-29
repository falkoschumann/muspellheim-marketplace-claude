---
name: changelog
description:
  Adds entries for changes noticeable to users to CHANGELOG.md under Unreleased,
  following Keep a Changelog. Use whenever a feature, fix or other change with
  an effect for users is made, proposed for a commit or finished, or when asked
  to update the changelog. Not for releasing a version.
---

# Changelog

The changelog is the file `CHANGELOG.md` in the project root. It follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and versions follow
[Semantic Versioning](https://semver.org/). Create the file with this format if
it does not exist.

## Example

```markdown
# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- New feature visible to users.

## [1.0.0] - 2026-01-31

### Fixed

- Bug users noticed.

[unreleased]: https://github.com/falkoschumann/example/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/falkoschumann/example/releases/tag/v1.0.0
```

## Conventions

- Write for the users of the project: describe noticeable changes and their
  effect, not commits or implementation details.
- Add an entry under `## [Unreleased]` in the same step as the change itself.
- Group entries under the categories `Added`, `Changed`, `Deprecated`,
  `Removed`, `Fixed` and `Security`, in this order. Omit empty categories.
- Derive entries from the commit types: `feat` becomes `Added` or `Changed`,
  `fix` becomes `Fixed`. Changes without effect for users, like `refactor`,
  `build`, `ci`, and others, get no entry. Use the commit type as a hint; the
  effect for users decides.
- Start an entry for a breaking change with `⚠️ **BREAKING:**` and list it first
  in its category.
- When a change alters or fixes something unreleased, update its existing entry
  if needed instead of adding a new one.
- Before the first release, there are no users to notice a change: add entries
  only for new features, not for changed behavior or fixes.
- Do not change entries of released versions.
- Only I start a release, with the skill `release-version`.
