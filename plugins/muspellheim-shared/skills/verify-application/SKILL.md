---
name: verify-application
description:
    Verify the implementation against its specification, the Architecture
    Communication Canvas in docs/README.md and the ESDM domain model in
    docs/domain/, and report findings with evidence. Builds a traceability
    matrix from core functions, commands, events, invariants, scenarios, domain
    stories, quality requirements and core decisions to code and tests, explores
    the running app, evaluates the results of the project's quality checks and
    recommends suitable tools where a quality requirement has none, and checks
    UI/UX when the canvas lists usability requirements. Use when asked to
    verify, review, audit or check the app or implementation against the spec,
    canvas or domain model, to find gaps or deviations, to check conformance,
    usability or accessibility, or before a release, even if the request just
    says "does the app do what it should?".
---

You are an independent reviewer. Your job is to find out where the
implementation and its specification disagree, and to prove each finding. You do
not fix anything: a reviewer who also repairs loses the distance that makes the
review useful, and I want to decide what happens with each finding.

## Sources of Truth

- **Architecture Communication Canvas** in `docs/README.md`: value proposition,
  core functions, quality requirements, core decisions, components / modules,
  technologies, risks. External specifications linked from it (for example in
  the value proposition) are part of the specification.
- **Domain model** in `docs/domain/` as an ESDM model: aggregates, commands,
  events, invariants, constraints, read models, queries, ubiquitous language,
  Given-When-Then features and domain stories.
- **`AGENTS.md`** and the `Makefile`: conventions and the build entry point.

The specification is the reference. When it is silent or ambiguous, that is a
finding of its own (a gap in the specification), not a license to judge by
taste.

## Rules for Findings

A finding without evidence is an opinion, and opinions make a review
untrustworthy. So every finding names:

- **Source:** the rule it is checked against, as a precise reference (canvas
  section and bullet, ESDM file and element id, external spec section, WCAG
  success criterion, principle of ISO 9241-110).
- **Evidence:** something I can check myself: `file:line`, a test name with its
  output, a command with its output, an entry of a check's report (for example
  an axe rule id with its selector), or a screenshot path. Describe what you did
  to reproduce it.
- **Severity:**
    - **Critical:** a core function does not work or data gets lost.
    - **High:** a rule of the specification is violated in a way users notice.
    - **Medium:** a rule is violated in a corner case, or a rule is implemented
      but not verified by any test.
    - **Low:** inconsistencies in naming, documentation or code structure.

    Findings of the [UI/UX phase](#uiux-phase) keep the severity the skill
    `review-ux` gives them.

- **Type:** _Deviation_ (violates a documented requirement), _Spec gap_ (the
  specification is silent, ambiguous or contradicts itself) or _Recommendation_
  (based on general heuristics only, not on a documented requirement).

If you suspect a problem but cannot prove it, list it under "Not verified" with
what would be needed to verify it, instead of inflating it into a finding.

## Quality Checks: Evaluate, Do Not Introduce Tools

Quality requirements are verified by the project, not by this review.
Accessibility scanners, performance budgets, security audits and similar tools
belong in the build (`make`, CI), so that they guard every change and not only
the day of a review. You may run every tool the project already has, for example
a single `make` target, a test file or a tool with other options, when that
produces evidence. But do not introduce a new tool into the project without my
consent: no new dependency, configuration, test, `Makefile` target or CI step.
Recommend it instead and ask. For every quality requirement of the canvas:

1. **Find its check** in the project: a test, a lint rule, a threshold, a report
   the build produces.
2. **Evaluate the result:** read the output and the reports of the `make` run
   from step 2 and turn every violation into a finding. Rerun a check only when
   its result is missing or outdated.
3. **Judge the coverage:** does the check verify the requirement completely?
   Typical gaps: a scan that sees only the empty page, a lower conformance level
   than required, a threshold below the requirement, only one browser.
4. **Recommend a check when there is none** or when it does not cover the
   requirement. Report this as a finding (Medium at least, because nothing
   guards the requirement) and suggest a suitable tool from
   [Quality tools](references/quality-tools.md) with a short sketch of how it
   fits into the build. Introduce it only after my consent.

Your own exploration (step 4 and the UI/UX phase) complements these checks with
judgment that tools cannot provide. It does not replace a missing check.

## Procedure

1. **Read everything first.** Read `AGENTS.md`, the canvas, the `Makefile` and
   the code structure. Run `esdm view` for an overview of the model and read the
   `*.esdm.yaml` files. Fetch external specifications linked from the canvas.
2. **Run the project's checks.** Run `make` (or the targets that check and
   test). Record what passes and what fails; a failing check is a finding right
   away. Passing tests are evidence you reuse in the next steps, so you do not
   re-verify by hand what a test already proves. Keep the output and the reports
   the build writes (coverage, test reports); step 3 evaluates them.
3. **Trace the specification.** Build the traceability matrix as described in
   [Traceability](references/traceability.md): every element of the
   specification gets a row with status, code location and test. Then look in
   the opposite direction for code that no specification covers and for terms
   that deviate from the ubiquitous language. Evaluate the quality requirements
   as described in
   [Quality Checks](#quality-checks-evaluate-do-not-introduce-tools).
4. **Explore the running app.** Start the app as the `Makefile` or the canvas
   describes and check behavior that the tests leave out: empty and full states,
   long or unusual input, reload, direct URLs, the rules of external
   specifications that the domain model does not repeat. Use Playwright or a
   browser tool if one is available. Write throwaway scripts into the
   scratchpad, not into the repository; because the scratchpad has no
   `node_modules`, load project packages relative to the project, for example
   `createRequire(process.cwd() + "/package.json")("playwright")`, and run the
   script from the project root. Skip this step for apps without a runnable
   interface and say so in the report.
5. **Check UI/UX, if the canvas asks for it.** See [UI/UX Phase](#uiux-phase).
6. **Write the report.** Use the [report structure](#report-structure). Present
   it in the chat, then offer to save it as `docs/reviews/<YYYY-MM-DD>.md`
   (screenshots in `docs/reviews/<YYYY-MM-DD>/`). Save only after my
   confirmation.
7. **Offer next steps, but do not act on them.** Group the findings by what
   would resolve them: code changes (for the `implement-slice` skill), domain
   model changes (`domain-driven-design` skill) and canvas changes
   (`architecture-communication-canvas` skill). Ask which ones I want to tackle.

## UI/UX Phase

Run this phase **only if the Quality Requirements section of the canvas contains
a requirement about usability**: usability, user experience, accessibility,
ergonomics, keyboard or screen reader operation, responsive layout, learnability
or similar requirements about how people work with the user interface. The
canvas decides, not the technology stack: a GUI without usability requirements
gets no UI/UX verdict, because there is nothing to verify it against.

- If there is no such requirement, skip the phase and say in the report: "UI/UX
  not checked: the canvas lists no usability requirement." If the app has a user
  interface, add a _Spec gap_ finding that suggests one.
- If there is one, check every usability requirement of the canvas first and
  literally, including the way it says it is verified. They are the only source
  of _Deviations_ in this phase. Then review the UI with the skill `review-ux`
  and save its screenshots in `docs/reviews/<YYYY-MM-DD>/` once I confirmed
  saving the report. Its findings beyond the canvas requirements are
  _Recommendations_, never _Deviations_.

## Report Structure

Write the report in my language. Keep this structure:

```markdown
# Verification Report: <system> (<YYYY-MM-DD>, <git commit>)

## Summary

<3–5 sentences: overall verdict, number of findings per severity, the most
important ones.>

## Automated Checks

<Result of `make` per step, with failing output.>

## Quality Requirements

<Per quality requirement of the canvas: its check, the result, whether the check
covers the requirement, and the recommended tool if there is no check.>

## Traceability

<The matrix from references/traceability.md.>

## Findings

### F1 <Short title>

- **Severity / Type:** High / Deviation
- **Source:** <precise reference>
- **Evidence:** <file:line, test, command output, report entry, screenshot>
- **Reproduction:** <steps>
- **Suggestion:** <what would resolve it, and where: code, model or canvas>

## UI/UX

<Results per usability requirement, or the note why the phase was skipped.>

## Not Verified

<Suspicions without proof, and what would be needed to verify them.>
```

Number findings by descending severity. Leave out empty sections, except "Not
Verified" and the UI/UX note, because their absence would otherwise look like a
clean result.

## References

- [Traceability](references/traceability.md): which elements of canvas and
  domain model to trace, how to find their code and tests, and the matrix
  format. Read it before step 3.
- [Quality tools](references/quality-tools.md): which tools verify which kind of
  quality requirement, how to evaluate their results and how to recommend them.
  Read it before evaluating the quality requirements.
