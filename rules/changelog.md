# Changelog

The changelog is the file `CHANGELOG.md` in the project root. It follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and versions follow
[Semantic Versioning](https://semver.org/).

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

## Release

Release a version only when I ask for it:

- Rename `## [Unreleased]` to `## [x.y.z] - YYYY-MM-DD` and add a new, empty
  `## [Unreleased]` above it.
- Propose the version from the entries: a breaking change, including any
  `Removed` entry, bumps the major version; an `Added`, `Changed` or
  `Deprecated` entry the minor version; `Fixed` and `Security` entries only the
  patch version.
- Update the comparison links at the end of the file if they exist.
