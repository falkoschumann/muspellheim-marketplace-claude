# Agent Instructions

## Commands

- `make check` runs a full build.
- `make check` lints the plugins and checks code style. Try `make fix` before
  fixing issues manually.
- `make fix` fixes findings from `make check`.
- `make release` creates a new release, never run it without my confirmation.

## Conventions

- Use [Semantic Versioning](https://semver.org) when bumping a version for
  release.
- Keep the "Usage" list in `plugins/*/README.md` in sync with skills, agents and
  hooks.
- Use [Conventional Commits](https://www.conventionalcommits.org) for commits.
- Commit only after my explicit approval.

### Skills

The guidelines combine the
[Agent Skills specification](https://agentskills.io/specification) with
best-practices.

Directory structure:

```plaintext
skill-name/
├── SKILL.md          # Required: metadata + instructions
├── scripts/          # Optional: executable code
├── references/       # Optional: documentation
├── assets/           # Optional: templates, resources
└── ...               # Any additional files or directories
```

- `name`: max 64 characters, must match the parent directory name.
- `description`: describe what the skill does, when to use it and, if needed,
  what it is not for, in 1 to 3 sentences; aim for 200 to 400 characters. Max
  1024 characters.
- Body: as short as possible; aim for 50 to 200 lines; fewer lines are fine;
  split longer text into reference files. Link them directly from `SKILL.md` or
  from an index file linked there, which says when to read each of them. Give
  files over 100 lines a table of contents.
  - Start with the goal.
  - Follow with a workflow, if any.
  - Add a checklist, conventions and guidelines as needed.
- Write for an experienced colleague, not like a textbook: only what an agent
  would not know or decide differently on its own.
- Keep skills independent of programming languages; put details specific to a
  programming language in a skill's reference file.
