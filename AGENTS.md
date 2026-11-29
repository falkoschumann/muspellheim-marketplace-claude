# Agent Instructions

This repo is a Claude Code plugin marketplace. `plugins/` is content shipped to
other projects – it is not instructions for working on this repo.

## Commands

- `make check` validates marketplace and plugin manifests and runs Prettier.
- `make fix` formats all files.
- Never run `make release` unless asked; it pushes a tag.

## Conventions

- Do not bump `version` in
  `plugins/muspellheim-shared/.claude-plugin/plugin.json` on your own. It is
  bumped only for a planned release and follows Semantic Versioning.
- Keep the "Usage" list in `README.md` in sync with skills and hooks.
- Keep skills independent of programming languages; put details specific to a
  programming language in a skill's `references/` folder.
- Commits follow
  `plugins/muspellheim-shared/skills/conventional-commits/SKILL.md`.
