# Quality Tools

Each quality requirement of the canvas needs a check in the build. This file
helps to judge an existing check and to recommend one when it is missing. You
evaluate the results of these tools. You may run tools the project already has,
but you introduce a new one (dependency, configuration, test, `Makefile` target,
CI step) only after my consent.

## Choosing a Recommendation

Recommend a tool that fits the stack named under Technologies in the canvas and
reuses what the project already has: a project with Playwright gets an axe scan
inside its Playwright tests, not a separate crawler. Name in each
recommendation:

- the tool and the package to install,
- where the check lives (test file, config, `Makefile` target),
- what it covers: pages, states, conformance level or threshold,
- what stays manual, because no tool covers it.

Then propose to record the tool under Technologies in the canvas and the check
in the quality requirement ("verified by …"). Changing the canvas is my
decision, so propose it; do not do it.

## Tools by Kind of Requirement

| Requirement                     | Recommended check                                                                                                       | Evaluate                                                   |
| ------------------------------- | ----------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------- |
| Accessibility (WCAG)            | axe-core: `@axe-core/playwright` in E2E tests, `vitest-axe` or `jest-axe` in component tests; Pa11y CI for static sites | Violations, scanned pages and states, WCAG tags            |
| Keyboard operation              | Playwright tests that run each core function with `page.keyboard` only and assert the focused element                   | Which core functions are covered, focus after each action  |
| Screen reader semantics         | Playwright `toMatchAriaSnapshot` or queries by role and accessible name                                                 | Names and roles of all controls                            |
| Responsive layout, reflow       | Playwright projects or tests with small viewports (320 px), optionally visual comparisons                               | Viewports covered, horizontal overflow                     |
| Visual consistency              | Playwright `toHaveScreenshot` against approved baselines                                                                | Diff results, whether baselines are reviewed               |
| Browser support                 | Playwright projects for Chromium, Firefox and WebKit                                                                    | Which browsers run in the build                            |
| Performance (web)               | Lighthouse CI with budgets, `web-vitals` in the app                                                                     | Scores and budgets against the numbers in the requirement  |
| Performance (backend), load     | k6, Gatling or JMeter with thresholds                                                                                   | Percentiles against the requirement, realistic data volume |
| Maintainability, test coverage  | Coverage thresholds of the test runner (V8, Istanbul, JaCoCo)                                                           | Thresholds against the requirement, excluded files         |
| Module boundaries, architecture | Sheriff, dependency-cruiser, ArchUnit                                                                                   | Rules against the components diagram                       |
| Code complexity, style          | Linter rules (for example ESLint `complexity`), formatter check                                                         | Rules against the requirement                              |
| Security of dependencies        | `npm audit`, `bun audit`, OWASP Dependency-Check, Dependabot or Renovate                                                | Open advisories by severity                                |
| Security of the application     | Semgrep or CodeQL (static), OWASP ZAP baseline scan (dynamic)                                                           | Findings by severity, scanned routes                       |
| Reliability, robustness         | Tests for error paths: corrupt storage, network failure, invalid input                                                  | Which failure modes are tested                             |

When a requirement fits none of these rows, look for the established tool of the
stack and say that the recommendation is less certain.

## Evaluating Results

- **Read before rerunning.** Use the output of the `make` run in step 2 and the
  reports the build writes (for example `coverage/`, `playwright-report/`,
  `test-results/`, `reports/`). Find out where they are from the `Makefile`, the
  test configuration and the tests themselves. Rerun a single check only when
  its result is missing or outdated. If a report is missing because the build
  does not write it, that is part of the finding.
- **Compare with the requirement, not with the tool's defaults.** A Lighthouse
  score of 90 means nothing if the requirement says "answers within 1 second".
- **Look for blind spots.** Skipped tests, excluded files, a scan of one page,
  one browser, a lower WCAG level than required. A passing check with a blind
  spot is a Medium finding, because it suggests a safety that does not exist.
- **Separate certain from uncertain results.** Tools mark some results as
  incomplete or needing review; list them under "Not verified" unless you can
  confirm them.
