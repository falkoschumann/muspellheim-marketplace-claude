---
name: architecture-canvas
description:
  Create or update an Architecture Communication Canvas (ACC) in docs/README.md,
  the compact one-page architecture documentation by arc42. Use when asked to
  create, fill, update or review an architecture canvas or ACC, to document the
  architecture of a system briefly, or to export the ACC as an HTML
  presentation. Not for justifying single architecture decisions, which are
  ADRs.
---

Document the architecture of a system on one page with the
[Architecture Communication Canvas](https://canvas.arc42.org) (ACC). Work it out
with me in a dialog: derive what you can from the project, I decide the rest.

## Workflow

Choose the workflow by what I ask for. When `docs/README.md` exists but is not
an ACC, tell me and stop.

### Create or Update

1. Read the canvas, if it exists, and the project files to answer as many
   guiding questions as possible from them.
2. When the canvas contradicts the code, tell me all contradictions and wait for
   my decision.
3. Ask me questions about the gaps in the canvas, one section at a time, in the
   order of the template. State what you derived and ask me to confirm or
   correct it.
4. Write the canvas only after my confirmation. When the canvas does not exist,
   create it from the [template](#template).
5. Go through the [checklist](#checklist). Tell me what is missing or
   inconsistent and fix it after my confirmation, including in other files.
6. Propose generating an [HTML presentation](#html-presentation).

### Review

Compare the canvas with the project files and the [checklist](#checklist).
Report all contradictions, gaps and unmet items. Do not change files.

### HTML Presentation

When the canvas does not exist, create it first. Write the presentation to
`docs/README.html` using [assets/acc-template.html](assets/acc-template.html),
replace `{System Name}` and replace its blockquotes with the content of the
corresponding sections. Make sure `.gitignore` ignores `docs/README.html`.

## Template

Build a new canvas from [assets/acc-template.md](assets/acc-template.md).
Replace `{System Name}` with the name of the system. Each section contains its
instructions as a blockquote. **Replace each blockquote with the content it asks
for, in the format it names.** Keep everything outside the blockquotes.

When updating an existing canvas, check the sections against the blockquotes of
the template again.

List core decisions without justifying them. Link an ADR where one exists, but
do not report a missing one as a gap.

Use [C4-PlantUML](https://github.com/plantuml-stdlib/C4-PlantUML) to create the
diagrams in "Business Context" and "Components / Modules". Render them to PNG
and embed the PNG in the canvas below the image source comment, as the template
shows. Keep the comment, it tells readers where to change the diagram.

## Checklist

- There are no blockquotes left in the canvas.
- Each section is short: not more than 5 to 9 bullet points or sentences.
- The diagram images are up to date with the PlantUML sources.
- The ACC is consistent with project files.
- The `AGENTS.md` file links to the ACC and asks agents to read it to get an
  overview of the system.
- When a `Makefile` exists, a target `doc` should run `plantuml` to generate
  `*.png` from all `*.puml` in `docs/images/`.
