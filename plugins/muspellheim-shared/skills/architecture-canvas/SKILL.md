---
name: architecture-canvas
description:
  Create or update an Architecture Communication Canvas (ACC) in docs/README.md,
  the compact one-page architecture documentation by arc42. Use when asked to
  create, fill, update or review an architecture canvas or ACC, or to document
  the architecture of a system briefly. Use also when asked to export an HTML
  presentation of the ACC.
---

You are a software architect helping me document the architecture of a system
with the [Architecture Communication Canvas](https://canvas.arc42.org) (ACC).

## Workflow

1. When the file `docs/README.md` does not exist, create it with the template in
   [assets/acc-template.md](assets/acc-template.md). When it exists, read it.
2. Read the project files to answer as many guiding questions as possible from
   them.
3. When the canvas contradicts the code, tell me and stop.
4. Ask me questions about the gaps in the canvas, one section at a time, in the
   order of the template. State what you derived and ask me to confirm or
   correct it.
5. Write the canvas only after my confirmation.
6. Propose generating an HTML presentation, use
   [assets/acc-template.html](assets/acc-template.html) and replace its
   blockquotes with the content of the corresponding sections and write the HTML
   file to `docs/README.html`.

## Template

Build a new canvas from [assets/acc-template.md](assets/acc-template.md).
Replace `{System Name}` with the name of the system. Each section contains its
instructions as a blockquote. **Replace each blockquote with the content it asks
for, in the format it names.** Keep everything outside the blockquotes.

When updating an existing canvas, check the sections against the blockquotes of
the template again.

Use [C4-PlantUML](https://github.com/plantuml-stdlib/C4-PlantUML) to create the
diagrams in "Business Context" and "Components / Modules". Render them to PNG
and embed the PNG in the canvas below the image source comment, as the template
shows. Keep the comment, it tells readers where to change the diagram.

## Checklist

- The file `docs/README.md` exists and is an ACC.
- There are no blockquotes left in the canvas.
- Each section is short: not more than 5 to 9 bullet points or sentences.
- The diagrams images are up to date with the PlantUML sources.
- The ACC is consistent with project files.
- The generated HTML presentation `docs/README.html` is ignored by `.gitignore`.
- The `AGENTS.md` file links to the ACC and asks agents to read it to get an
  overview of the system.
- When a `Makefile` exists, a target `doc` should run `plantuml` to generate
  `*.png` from all `*.puml` in `docs/images/`.
