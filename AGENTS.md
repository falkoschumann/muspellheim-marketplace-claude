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
- Keep the "Usage" list in `README.md` in sync with skills, agents and hooks.
- Commits follow `plugins/muspellheim-shared/skills/commit-changes/SKILL.md`.

## Skills

Skills live in `plugins/*/skills/`. Limits of the
[Agent Skills](https://agentskills.io) specification:

- `name`: lowercase letters, digits and hyphens, max 64 characters, same as the
  directory
- `description`: max 1024 characters
- Body: max 500 lines

Guidelines:

- Name a skill after the artifact it maintains, like `changelog`, or after its
  activity as verb and noun when it has no artifact of its own, like
  `implement-slice`. Name background guidelines `<topic>-guidelines`.
- `description`: what the skill does, when to use it, and what it is not for, in
  1 to 3 sentences; aim for 200 to 400 characters.
- Body: as short as possible; split into reference files beyond about 200 lines.
  Link them directly from `SKILL.md`, and give files over 100 lines a table of
  contents.
- Write for an experienced colleague, not like a textbook: only what Claude
  would not know or decide differently on its own.
- Do not duplicate what the project already documents (schemas, `AGENTS.md`,
  other skills); refer to it.
- One topic per skill, without overlapping triggers. Refer to other skills by
  name and use the same terms and conventions across all skills.
- Keep skills independent of programming languages; put details specific to a
  programming language in a skill's `references/` folder.
- Use `user-invocable: false` for guidelines other skills load, and
  `disable-model-invocation: true` for actions only I start.

## Agents

Agents live in `plugins/*/agents/`. Name an agent after its role, like
`slice-implementer`. Let it preload the skills it works with instead of
repeating them, and keep its own instructions to what differs from running the
skill in the main conversation.
