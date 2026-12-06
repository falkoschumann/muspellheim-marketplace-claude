# Application and Infrastructure

## Application Layer

One handler per use case that the UI calls. The UI passes plain data (DTOs) and
gets back a result or a `Rejection` unchanged from the domain.

A command handler:

1. Parses the DTO into a valid command with the constructor functions of the
   value objects and entities, and adds generated ids and the current time. It
   returns the `Rejection` when parsing fails.
2. Loads the state or the events through a repository port, as the storage
   mechanism of the canvas decides.
3. Runs `decide` and returns a `Rejection` unchanged.
4. Applies the events with `evolve` and `project`, persists the events or the
   new state, and notifies the UI.

A query handler parses the DTO the same way and runs the query on the read
model. Queries go through the application layer too, so the UI depends only on
it.

An automation handler subscribes to the events of its policy or process manager,
runs `react` and sends the commands through the command handlers.

## Infrastructure

Each adapter implements a port of the application layer as a nullable
infrastructure wrapper, as the skill `test-guidelines` describes.
