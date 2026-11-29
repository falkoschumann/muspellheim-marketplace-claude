# Traceability

The traceability matrix shows for every element of the specification where it is
implemented and which test proves it. It turns "looks complete" into a list I
can check row by row, and its empty cells are where findings come from.

## Elements to Trace

From the **canvas** (`docs/README.md`):

| Element              | Look for                                                                                                         |
| -------------------- | ---------------------------------------------------------------------------------------------------------------- |
| Core function        | A UI path and an acceptance or UI test that exercises it                                                         |
| Quality requirement  | Its check in the build, the result and whether it covers the requirement (see [Quality tools](quality-tools.md)) |
| Core decision        | Code that follows it, and nothing that works around it                                                           |
| Components / Modules | Directories and dependencies that match the diagram                                                              |
| Technologies         | Dependencies and tooling that match the list, no undeclared ones                                                 |
| External spec        | Each rule of a linked specification, one row per rule                                                            |

From the **domain model** (`docs/domain/`, use `esdm view` for the overview):

| Element                  | Look for                                                      |
| ------------------------ | ------------------------------------------------------------- |
| Command                  | A handler or decision function with the command's name        |
| Event                    | A type and an evolve or projection step with the event's name |
| Invariant, constraint    | The check in the decision function and a rejecting scenario   |
| Read model, query        | A projection and a query function with matching names         |
| Given-When-Then scenario | A test that runs it and passes, not skipped or pending        |
| Domain story             | An acceptance test whose steps follow the story's sentences   |
| Ubiquitous language      | Names in code, tests and UI; terms listed under `avoid`       |

Search by the names of the model, converted to the casing of the language
(`add-todo` becomes `addTodo`, `AddTodo`, `add_todo`). When a name does not
appear at all, search for its meaning before reporting it as missing: it may be
implemented under a deviating name, which is a finding of its own (Low).

## Statuses

- ✅ **Fulfilled:** implemented and proven by a passing test or check.
- 🟡 **Unverified:** implemented, but no test or check proves it. Severity
  Medium at least, because nothing stops a regression.
- ⚠️ **Partial:** implemented with a deviation from the rule.
- ❌ **Missing:** not implemented.
- ❓ **Not checkable:** the rule is too vague to verify. This is a _Spec gap_.

## Matrix Format

One table per source, so the matrix stays readable. Link findings by their
number. Give every element with a status other than ✅ its own row. Fulfilled
elements of the same kind may share a row (for example "6 commands, 8 events"),
as long as the evidence names where they are proven; otherwise the matrix grows
too long to review.

```markdown
### Domain model

| Element                               | Status | Code                        | Test / Evidence                        | Finding |
| ------------------------------------- | ------ | --------------------------- | -------------------------------------- | ------- |
| command `add-todo`                    | ✅     | `src/domain/…/decide.ts:12` | scenario `add-todo` (passing)          |         |
| invariant `title-not-empty`           | ⚠️     | `src/domain/…/decide.ts:30` | scenario `reject-add-with-empty-title` | F3      |
| story `tidy-up-todo-list`, sentence 4 | 🟡     | `src/ui/filters.tsx:8`      | none                                   | F5      |
```

## Reverse Direction

After the matrix, look for what the specification does not cover:

- Behavior in code that no command, query, core function or external rule asks
  for (for example an extra button, a hidden shortcut, an extra stored field).
  Report it as a _Spec gap_ when it seems intended, as a _Deviation_ when it
  contradicts a decision.
- Tests that test behavior the specification does not describe.
- Terms in code, tests or UI text that are not in the ubiquitous language, or
  that are listed under `avoid` (respect exceptions the model names, such as UI
  text).
