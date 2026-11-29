---
name: architecture-guidelines
description:
    Layers and module structure of the functional core, imperative shell
    architecture with ports and adapters. Use when adding, moving or
    restructuring code, modules or layers, or when deciding where code belongs.
user-invocable: false
---

- Implement the functional core, imperative shell pattern, a variant of the
  hexagonal architecture (ports and adapters), with the following layers:
    - The composition root creates and orchestrates the other layers
    - `application` orchestrates `domain` and `infrastructure` (object oriented)
      and defines the ports it needs
    - `domain` implements the domain logic of the core (pure functional)
    - `infrastructure` implements the I/O parts of the shell as adapters of the
      ports (object oriented)
    - `ui` implements the user interface parts of the shell (idiomatic for the
      UI technology)
        - The UI root creates and orchestrates the UI layers
        - `components` contains reusable components
        - `layouts` contains reusable layouts built from components
        - `pages` contains pages, each built from a layout and components
        - Each component, layout and page is a module of its own. Group it
          together with the helper modules only it uses. Modules used by more
          than one page belong to `components`.
    - `shared` optional layer with domain-independent code shared between layers
- `domain` depends on no other layer except `shared`.
- `application` depends on its ports, not on `infrastructure`. The composition
  root connects the adapters to the ports.
