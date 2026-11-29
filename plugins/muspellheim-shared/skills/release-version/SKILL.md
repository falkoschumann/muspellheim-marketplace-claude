---
name: release-version
description:
    Release a new version in CHANGELOG.md from the entries under [Unreleased]
    and propose the version number following Semantic Versioning.
disable-model-invocation: true
---

The changelog is the file `CHANGELOG.md` in the project root. It follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and versions follow
[Semantic Versioning](https://semver.org/).

## Workflow

1. Read the entries under `## [Unreleased]`. Stop and tell me when there are
   none.
2. Propose the version from the entries and wait for my confirmation:
    - A breaking change, including any `Removed` entry, bumps the major version.
    - An `Added`, `Changed` or `Deprecated` entry bumps the minor version.
    - `Fixed` and `Security` entries bump only the patch version.
3. Rename `## [Unreleased]` to `## [x.y.z] - YYYY-MM-DD` with today's date and
   add a new, empty `## [Unreleased]` above it.
4. Update the comparison links at the end of the file if they exist.

Do not change entries of released versions.
