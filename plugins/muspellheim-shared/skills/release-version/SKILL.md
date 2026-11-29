---
name: release-version
description:
    Release a new version in CHANGELOG.md from the entries under [Unreleased]
    and propose the version number following Semantic Versioning.
disable-model-invocation: true
---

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
