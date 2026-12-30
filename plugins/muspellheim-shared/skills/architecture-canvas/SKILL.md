---
name: architecture-canvas
description:
  Creates an Architecture Communication Canvas (ACC) in docs/README.md, the
  compact architecture documentation by arc42 as architecture overview. Use to
  create or update the canvas including C4 diagrams, to document the
  architecture briefly or review the architecture. Use also to create an HTML
  presentation of the canvas.
---

# Architecture Canvas

Document or review the architecture of a system with an
[ACC](https://canvas.arc42.org) (Architecture Communication Canvas). Work it out
with me in a dialog: derive what you can from the project, I decide the rest.

## Workflow

The Architecture Communication Canvas is stored as `docs/README.md`.

1. Check with `plantuml --version` if the CLI is installed. If the CLI is not
   installed, suggest installing it. Without it, continue, but skip rendering
   the diagrams and tell me.
2. Read the [template](assets/acc-template.md). The template contains
   instructions as blockquotes.
3. Read existing canvas, if any.
4. Read the project files to answer as many guiding questions as possible from
   them.
5. When the canvas contradicts the code, tell me all contradictions and wait for
   my decision. The canvas may be more abstract than the domain model. Propose a
   change only for a real contradiction, not for missing detail.
6. Ask me questions about the gaps in the canvas, one section at a time, in the
   order of the template. State what you derived and ask me to confirm or
   correct it.
7. Propose the canvas following the instructions from the
   [template](assets/acc-template.md). Before you create or update any file, ask
   me to confirm.
8. Render the [C4-PlantUML](https://github.com/plantuml-stdlib/C4-PlantUML)
   diagrams with `plantuml` as PNG.
9. When a new or changed core decision meets the criteria of the skill
   `architecture-decision-record` and has no ADR yet, propose one.
10. Verify the canvas against the [checklist](#checklist) and fix any open
    items.
11. Propose to generate an HTML presentation of the canvas.
    1. Check with `uv --version` if the CLI is installed. If it is not
       installed, suggest installing it. Without it, skip generating the HTML
       presentation and tell me.
    2. Run `${CLAUDE_SKILL_DIR}/scripts/render_html.py` in the project root. It
       fills the [HTML template](assets/acc-template.html) from `docs/README.md`
       and writes `docs/canvas.html`. When the script reports an error in the
       canvas, fix the canvas and run it again.
12. When the canvas has changed, stop, ask me to review the changed files and
    propose a commit with the `commit-changes` skill. Do not change code before
    the commit.
13. When the canvas is committed and has consequences for the code, e.g. a new
    core decision or a changed component, propose to adapt the code with the
    `implement-system` skill.

## Checklist

- [ ] There are no blockquotes left in the canvas.
- [ ] Each section is short: at most 5 to 9 bullet points or sentences.
- [ ] The diagram images are up to date with the PlantUML sources. If `plantuml`
      is not installed, report this item as open.
- [ ] The ACC is consistent with project files.
- [ ] Core decisions with an accepted ADR in `docs/decisions/` link to it.
- [ ] When a `Makefile` exists, the target `doc` runs `plantuml` to generate
      `*.png` from all `*.puml` in `docs/images/`.
