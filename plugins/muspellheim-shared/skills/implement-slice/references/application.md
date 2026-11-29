# Application and Infrastructure

## Persistence

The canvas decides what is stored. Look for a core decision about it; when there
is none, ask me and recommend one:

- **Store events** when history matters, when several read models are built from
  the same events, or when the canvas speaks of event sourcing. Loading means
  folding all events with `evolve`; the read models are projected from the same
  events. Keep a version per stream for optimistic concurrency when more than
  one writer exists.
- **Store state** when only the current state matters and the storage is simple,
  like a browser's `localStorage`. Keep `decide` and `evolve` anyway: the
  application layer runs `decide`, applies the events with `evolve` and
  `project`, and saves the new state. The domain stays testable with the
  Given-When-Then scenarios.

## Application Layer

One handler per use case that the UI calls. A command handler:

1. Loads the state or the events through a repository port.
2. Creates the command, including generated ids and the current time.
3. Runs `decide` and turns a `Rejection` into a result the UI can show.
4. Applies the events with `evolve` and `project`, persists and notifies the UI.

A query handler runs the query on the read model. Queries go through the
application layer too, so the UI depends only on it.

An automation handler subscribes to the events of its policy or process manager,
runs `react` and sends the commands through the command handlers.

## Infrastructure

Adapters implement the ports of the application layer, like a repository or an
event store. Test each adapter against its port; use test doubles only here, at
the edge of the shell.
