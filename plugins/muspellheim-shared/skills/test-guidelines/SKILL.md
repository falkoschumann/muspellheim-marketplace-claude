---
name: test-guidelines
description:
  Conventions for automated tests, like naming tests as specifications,
  Arrange-Act-Assert and deterministic tests without test doubles in the domain.
  Use when writing or changing tests.
user-invocable: false
---

- Name each test as a specification of its behavior: the subject and what it
  should do, like "something should do something" in an English domain and
  "etwas sollte etwas tun" in a German domain.
- Structure each test with Arrange-Act-Assert.
- Test behavior through the public interface, not the implementation.
- Verify one behavior per test.
- Keep tests deterministic: pass the current time, random values and generated
  identities in instead of reading them.
- Test without mocks:
  - Test the domain without test doubles.
  - Wrap each external dependency, like a database, the file system, the clock
    or an HTTP client, in an **infrastructure wrapper** that only translates
    between an application port and the dependency. Test it against the real
    dependency.
  - Make each wrapper **nullable**: a factory like `createNull()` replaces the
    dependency with an embedded stub in production code, configurable with the
    responses or stored data a test needs. Track what was written, so tests can
    check it.
  - Test the application and the UI with the nullable wrappers.

Determine the programming language of the project and read the matching
reference `references/<language>.md` if there is one.
