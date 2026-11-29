---
paths:
    - ".claude/skills/**"
---

# Skill Best Practices

Limits (Agent Skills specification):

- `name`: lowercase letters, digits and hyphens, max 64 characters, same as the
  directory
- `description`: max 1024 characters
- Body: max 500 lines

Guidelines:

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
- Use `user-invocable: false` for guidelines other skills load, and
  `disable-model-invocation: true` for actions only I start.

See also [Agent Skills](https://agentskills.io).
