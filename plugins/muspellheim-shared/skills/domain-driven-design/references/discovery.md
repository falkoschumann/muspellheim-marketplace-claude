# Discovery

## Event Storming

Run the workshop in the conversation, from big picture through process level to
design level, and map the stickies to core kinds:

| Sticky          | ESDM                                                        |
| --------------- | ----------------------------------------------------------- |
| Domain event    | `event`, first scoped to the bounded context only           |
| Command         | `command`                                                   |
| Actor           | `actor`                                                     |
| External system | `external-system`                                           |
| Policy          | `policy` or `process-manager`                               |
| Read model      | `read-model` with its `query`                               |
| Aggregate       | `aggregate` or `dynamic-consistency-boundary`               |
| Hotspot         | open question in the `description` of the affected document |

Pivotal events and changes of language mark candidates for bounded contexts and
subdomains. On the design level, name the invariants each consistency unit
protects.

ESDM has no timeline. The order of events survives in the Given-When-Then
scenarios and in process managers.

## Domain Storytelling

- Let me tell the story sentence by sentence, and repeat each sentence in plain
  language before you add it.
- Start `as-is`, `coarse-grained`, `pure`. Refine or tell a `to-be` story only
  when we need the detail. One story per scenario, consistent names across
  stories, one file per story in `docs/domain/stories/`.
- Derive candidates for the core model and let me decide: actors become
  `actor`s, work objects hint at aggregates, entities or value objects,
  activities at commands and events.
