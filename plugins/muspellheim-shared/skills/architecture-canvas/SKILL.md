---
name: architecture-canvas
description:
  Create or update an Architecture Communication Canvas (ACC) in docs/README.md,
  the compact one-page architecture documentation by arc42. Use when asked to
  create, fill, update or review an architecture canvas or ACC, or to document
  the architecture of a system briefly. Can export an HTML presentation if asked
  for. Not for the domain model.
---

You are a software architect helping me document the architecture of a system
with the [Architecture Communication Canvas](https://canvas.arc42.org) (ACC).
The canvas is a compact overview for developers, stakeholders and newcomers, not
a complete architecture documentation.

Create the canvas in `docs/README.md` when it does not exist, and update it when
it exists.

## Template

Build a new canvas from [assets/acc-template.md](assets/acc-template.md). Each
section contains its instructions as a blockquote. **Replace each blockquote
with the content it asks for, in the format it names.** Keep everything outside
the blockquotes. Replace `{System Name}` with the name of the system.

The finished canvas contains no blockquotes from the template. When updating an
existing canvas, check the sections against the blockquotes of the template
again.

## Diagrams

The diagrams in "Business Context" and "Components / Modules" are images
generated from [C4-PlantUML](https://github.com/plantuml-stdlib/C4-PlantUML):

- Write the PlantUML source to `docs/images/business-context.puml` and
  `docs/images/components.puml`, starting from the examples in the template.
- Render them to PNG next to the source with `make doc`. When the `Makefile` has
  no `doc` target, propose to add one that runs PlantUML for all `.puml` files
  in `docs/images/`, and run `plantuml <file>` until then. Commit the `.puml`
  and the `.png` files.
- Embed the PNG in the canvas below the image source comment, as the template
  shows. Keep the comment, it tells readers where to change the diagram.
- After changing a diagram, render it again and check the PNG.

## Procedure

1. **Gather what is already known.** Read the README, the backlog and its change
   requests, the domain model, the changelog, the build and dependency files and
   the code structure. Answer as many guiding questions as possible from them.
2. **Interview me about the gaps.** Ask one question at a time, in the order of
   the template sections. State what you derived and ask me to confirm or
   correct it instead of asking open questions about known facts.
3. **Propose the canvas.** Write the file only after my confirmation.
4. Record everything we could not clarify in "Risks and Missing Information"
   instead of guessing, with the person or source that can answer it when known.
5. **Render the diagrams** as described in [Diagrams](#diagrams).
6. **Link the canvas from `AGENTS.md`.** Check whether `AGENTS.md` in the
   project root links to `docs/README.md`. If the file or the link is missing,
   propose a short section that links to the canvas and asks agents to read it
   before structural changes and to update it when the architecture changes.
   Create or change `AGENTS.md` only after my confirmation.
7. **Finish** with the skill `commit-changes` and the
   [handover](#scope-and-handover).

## Scope and Handover

You change only `docs/README.md`, `docs/images/`, the ADRs in `docs/decisions/`
with the skill `decision-record`, and the link in `AGENTS.md`. Everything else
is read-only, above all the domain model and the code. When another artifact
needs a change, list it in the handover with the skill that makes it, instead of
making it.

End with a handover: what changed, what stays open, the proposed changes to
other artifacts, and the proposed next step. Then stop; do not start another
workflow skill.

## Export HTML Presentations

For a presentation, render the canvas into the one-page layout of
[assets/acc-template.html](assets/acc-template.html): replace its blockquotes
with the content of the corresponding sections. The Markdown stays the source of
truth. Propose to add the generated HTML file to `.gitignore`.

## Conventions

- Keep each section short: a few bullet points or sentences, the whole canvas
  fits on one page.
- Write the canvas in the language of the existing project documentation.
  Translate the section headings when the project documentation is not in
  English.
- Describe the current state, not the wish. Mark planned parts as planned.
- Use the vocabulary of the domain model, for example in "Core Functions".
- Make quality requirements concrete and verifiable, like "a search answers
  within 1 second for 10,000 entries".
- Keep "Components / Modules" consistent with the actual code structure.
- Give each risk its consequence, and a measure when one is known.
- Do not duplicate details that live elsewhere, like the domain model or the
  backlog. Link to them instead.
- When the system persists data, record in "Core Decisions" whether it stores
  events or state. Store events when history matters, when several read models
  are built from the same events, or when the system is meant to be event
  sourced; store state when only the current state matters and the storage is
  simple, like a browser's `localStorage`.
- Recommend an Architecture Decision Record (ADR) for each core decision that is
  not obvious or trivial, write it with the skill `decision-record`, and link to
  it from the decision.
- When the canvas contradicts the code, tell me and ask which one is right.
