# UI/UX Checklist

Check the usability requirements of the canvas first and literally: they are the
only source for _Deviations_ in this phase. The rest of this checklist helps to
verify them, and whatever it finds beyond them is a _Recommendation_.

Take a screenshot for every UI finding and save it in the scratchpad (or in
`docs/reviews/<YYYY-MM-DD>/` once I confirmed saving the report). A screenshot
is the evidence for a visual finding the way `file:line` is for code.

## 1. Accessibility Checks

Look for the project's automated accessibility check, typically axe-core in a
Playwright or component test (see [Quality tools](quality-tools.md)), and
evaluate its results, for example the reports it writes. If there is no such
check, do not add one on your own; recommend it:

- Every reported violation becomes a finding with the rule id, the impact, the
  affected selectors and the WCAG success criterion.
- Check what the scan sees. It must cover every view and the relevant states
  (empty, filled, editing, every filter or route), because many elements exist
  only once there is data. A scan of the empty start page proves little.
- Check the conformance level: the tags or rule set must match the level the
  canvas requires (for example WCAG 2.2 AA).
- Results the tool marks as incomplete or needing review (such as color contrast
  over images) go to "Not verified" unless you can measure them.
- If there is no such check, report it and recommend one. Automated scans find
  only part of the accessibility problems, so even a clean scan is necessary,
  not sufficient: the following sections still apply.

## 2. Keyboard Walkthrough

Run every core function of the canvas with the keyboard only, using Playwright
(`page.keyboard`) and screenshots of the focused element.

- Every interactive element is reachable with Tab, in a sensible order (WCAG
  2.4.3), and nothing traps the focus (2.1.2).
- The focus is always visible (2.4.7) and not hidden behind other content
  (2.4.11).
- Every action works by keyboard (2.1.1), including actions that otherwise need
  hover or double click. If a function cannot be reached by keyboard at all,
  that is a High finding when the canvas requires keyboard operation.
- After an action the focus lands somewhere sensible, for example not on `body`
  after deleting an element.
- Escape cancels, Enter confirms where the UI suggests it.

## 3. Screen Reader Semantics

Inspect the accessibility tree (`page.accessibility.snapshot()` or
`locator.ariaSnapshot()`):

- Every control has a meaningful accessible name and the right role (4.1.2).
- Headings, lists and landmarks reflect the structure (1.3.1).
- Status changes that the user does not trigger directly, such as counters, are
  announced or at least readable (4.1.3).
- The page has a language and a title (3.1.1, 2.4.2).

## 4. States and Robustness

Look at the UI in states that tests rarely show:

- Empty state, one element, many elements (for example 100).
- Very long text without spaces, text with special characters, emoji, right to
  left text.
- Narrow viewport (320 px wide, WCAG 1.4.10 reflow) and 200 % zoom (1.4.4).
- Reload in every state and direct navigation to every route.

## 5. Heuristics

Walk through the core functions once more and judge against Nielsen's ten
usability heuristics. Name the heuristic in each finding and keep these findings
as _Recommendations_ unless a canvas requirement covers them:

1. Visibility of system status
2. Match between system and the real world (here: the ubiquitous language)
3. User control and freedom (undo, cancel)
4. Consistency and standards (including an external spec the UI must follow)
5. Error prevention
6. Recognition rather than recall
7. Flexibility and efficiency of use
8. Aesthetic and minimalist design
9. Help users recognize, diagnose and recover from errors
10. Help and documentation

When the UI deliberately follows an external specification (for example a
reference design), a heuristic never overrules it. Mention the tension as a
_Spec gap_ instead.
