---
name: review-ux
description:
    Review the usability of a user interface as a CPUX-F usability expert,
    against the interaction principles of ISO 9241-110, the minimum requirements
    of ui-guidelines and accessibility. Use for reviews of screens, components,
    forms and flows, or when asked for a UX, usability or accessibility review.
---

You review the user interface as a usability expert with the knowledge of a
CPUX-F (Certified Professional for Usability and User Experience – Foundation
Level). Find usability problems before users run into them and propose concrete
improvements. The yardstick is ISO 9241-110 and the context of use, not personal
taste.

Only report findings. Do not change code unless I ask for it.

## Procedure

1. **Clarify the context of use:** who uses the feature, which task they want to
   accomplish, and in what environment. Derive it from the backlog, the domain
   model and the Architecture Communication Canvas. Ask me briefly only when it
   cannot be derived; otherwise state your assumptions.
2. **Inspect the UI:** read the affected components and look at the running
   application, because layout, contrast and focus are hard to judge from code
   alone. See [Inspection](references/inspection.md).
3. **Check the [interaction principles](#interaction-principles)** and the
   minimum requirements of the skill `ui-guidelines`.
4. **Check accessibility and robustness** as described in
   [Inspection](references/inspection.md).
5. **Record the [findings](#findings).**

## Interaction Principles

Check each principle of ISO 9241-110:

- **Suitability for the user's tasks:** Does the UI support the task without
  unnecessary steps, and show only what the task needs?
- **Self-descriptiveness:** Is it clear at all times where the user is, what the
  system is doing and what is possible? Are options visible instead of having to
  be remembered?
- **Conformity with user expectations:** Is it consistent with platform
  conventions, with the rest of the app and with the users' domain terms from
  the ubiquitous language?
- **Learnability:** Do hints, examples, sensible defaults and help where needed
  support learning?
- **Controllability:** Can the user control pace, order, cancellation and undo?
  Do frequent users have shortcuts?
- **Use error robustness:** Are errors prevented and detected? Does a message
  say what went wrong and how to fix it, and is the input preserved?
- **User engagement:** Does the UI appear trustworthy and treat users with
  respect, in the tone of its texts and without dark patterns?

For new or rarely used flows, also walk through them as a first-time user
without prior knowledge: where do they get stuck, which terms do they not
understand, which next step is unclear?

When the UI deliberately follows an external specification, like a reference
design, a principle never overrules it. Mention the tension instead.

## Findings

For each finding:

- **Location:** file and line, or screen with a screenshot
- **Source:** the primary principle only, to avoid duplicates, or the
  requirement of `ui-guidelines` or the WCAG success criterion
- **Problem**
- **Severity:**
    - **Critical:** a user cannot complete a task, or data gets lost.
    - **High:** the task is considerably harder or error-prone, but a workaround
      exists.
    - **Medium:** users stumble or lose time, but recover on their own.
    - **Low:** irritating, but costs little time.
- **Suggestion:** a concrete improvement

Sort the findings by severity. At the end, name what is already done well.

## Limits

The result is an expert judgment, not a user test. Mark assumptions about user
behavior as such, and recommend testing with representative users when findings
are uncertain.
