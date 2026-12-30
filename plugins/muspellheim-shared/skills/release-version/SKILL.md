---
name: release-version
description:
  Releases a new version in CHANGELOG.md from the entries under [Unreleased],
  proposes the version number following Semantic Versioning, removes completed
  tasks from BACKLOG.md and tags the release. Use only when I ask to release a
  version. Not for adding changelog entries.
disable-model-invocation: true
---

# Release Version

Release the entries under `## [Unreleased]` in `CHANGELOG.md` as a new version.
The file follows the format of the skill `changelog`.

## Workflow

1. Read the entries under `## [Unreleased]`. Stop and tell me when there are
   none.
2. Propose the version from the entries and wait for my confirmation:
   - A breaking change, marked with `⚠️ **BREAKING:**`, or a `Removed` entry
     bumps the major version.
   - An `Added`, `Changed` or `Deprecated` entry bumps the minor version.
   - `Fixed` and `Security` entries bump only the patch version.
3. Rename `## [Unreleased]` to `## [x.y.z] - YYYY-MM-DD` with today's date and
   add a new, empty `## [Unreleased]` above it.
4. Update the comparison links at the end of the file if they exist.
5. Set the version in project files like `package.json` and its lock file, if
   any.
6. Remove completed tasks (`[x]`) from `BACKLOG.md` if it exists.
7. Run the full build, like `make`. Stop and tell me when it fails.
8. Show me the changes and wait for my approval. Then commit as
   `chore: release x.y.z` and create the tag `vx.y.z`.

## Conventions

- Below 1.0.0, breaking changes and `Removed` entries bump only the minor
  version.
- Propose `0.1.0` as the first version.
