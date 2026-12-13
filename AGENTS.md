# Agent Instructions

This repo is a Claude Code plugin marketplace. `plugins/` is content shipped to
other projects – it is not instructions for working on this repo.

## Commands

- `make check` validates marketplace and plugin manifests and runs Prettier.
- `make fix` formats all files.
- Never run `make release` unless asked, because it creates tags.

## Conventions

- Do not bump `version` in a `plugins/*/.claude-plugin/plugin.json` on your own.
  It is bumped only for a planned release and follows
  [Semantic Versioning](https://semver.org).
- Keep the "Usage" list in `plugins/*/README.md` in sync with skills, agents and
  hooks.
- Use [Conventional Commits](https://www.conventionalcommits.org) for commits.
- Commit on main only after my explicit approval.

## Skills

Skills live in `plugins/*/skills/` and respect the specification and best
practices from [Agent Skills](https://agentskills.io):

- `name`: max 64 characters
- `description`: max 1024 characters
- Body: max 500 lines

Skill directory:

```plaintext
skill-name/
├── SKILL.md          # Required: metadata + instructions
├── scripts/          # Optional: executable code
├── references/       # Optional: documentation
├── assets/           # Optional: templates, resources
└── ...               # Any additional files or directories
```

### Guidelines

- `name`: Name a skill after the artifact it maintains, like `changelog`, or
  after its activity as verb and noun when it has no artifact of its own, like
  `implement-slice`. Name background guidelines `<topic>-guidelines`.
- `description`: describe what the skill does, when to use it and, if needed,
  what it is not for, in 1 to 3 sentences; aim for 200 to 400 characters.
- Body: as short as possible; aim for 50 to 200 lines; fewer lines are fine;
  split longer text into reference files. Link them directly from `SKILL.md`,
  and give files over 100 lines a table of contents.
  - Start with the goal
  - Follow with a workflow when the skill is not a `<topic>-guidelines` skill
  - Add a checklist, conventions and guidelines as needed
- Write for an experienced colleague, not like a textbook: only what an agent
  would not know or decide differently on its own.
- One topic per skill, without overlapping triggers. Refer to other skills by
  name and use the same terms and conventions across all skills.
- Keep skills independent of programming languages; put details specific to a
  programming language in a skill's reference file.
- Use `user-invocable: false` for guidelines other skills load, and
  `disable-model-invocation: true` for actions only I start.

## Agents

Agents live in `plugins/*/agents/`. Name an agent after its role, like
`slice-implementer`. Let it preload the skills it works with instead of
repeating them, and keep its own instructions to what differs from running the
skill in the main conversation.
