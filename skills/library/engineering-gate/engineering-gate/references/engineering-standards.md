# Engineering Standards Reference

Primary public standard:

- Google Engineering Practices: https://google.github.io/eng-practices/
- Code review overview: https://google.github.io/eng-practices/review/
- What to look for in a code review: https://google.github.io/eng-practices/review/reviewer/looking-for.html
- The Standard of Code Review: https://google.github.io/eng-practices/review/reviewer/standard.html
- Software Engineering at Google, Code Review chapter: https://abseil.io/resources/swe-book/html/ch09.html

Apply these criteria during planning and review:

- Design: Does the change belong here, integrate with the system, and respect existing boundaries?
- Functionality: Does it do what the user/developer needs, including edge cases?
- Complexity: Is it simpler than the alternatives and readable by future maintainers?
- Tests: Are tests appropriate, useful, and likely to fail when behavior breaks?
- Naming: Do names communicate domain meaning and reduce cognitive load?
- Comments: Do comments explain why, not restate what?
- Style: Does it follow existing repo style and language/framework conventions?
- Documentation: Did docs, READMEs, generated references, or operational notes change when behavior changed?

Testing rule:

- Unit tests for branching logic, parsers, state machines, data transforms, persistence, API behavior, permission logic, sync logic, and bug regressions.
- Integration/e2e tests when correctness depends on multiple modules or external boundaries.
- Visual/manual/smoke verification when the behavior is primarily user-facing or platform-specific.

Bad review signs:

- Claims of correctness without running the relevant checks.
- New abstractions without demonstrated simplification.
- Test additions that only assert implementation details or cannot fail on the real bug.
- Dependency additions without source, maintenance, and risk checks.
- Local style overwritten by generic framework advice.
- "Should work" reasoning where a concrete command or functional flow is feasible.

Broad cleanup rule:

- Inventory candidate work first.
- Classify each item as mechanical, judgment-required, blocked, or out of scope.
- Complete mechanical items that fit the requested scope.
- Stop before silently choosing among product or architecture options.
- Report any remaining placeholder, TODO, disabled check, or incomplete path with path, reason, impact, and required decision.

Cleanup examples:

- Mechanical: formatting, generated-file refresh, compiler-assisted rename, test-backed dead-code removal, behavior-preserving deprecated API replacement.
- Judgment-required: new abstraction, public API behavior change, dependency replacement, data model redesign, product/UX behavior choice.
- Blocked: missing credentials, unavailable service, unclear owner, failing baseline unrelated to the task.
- Out of scope: unrelated TODOs, nearby refactors not needed for the request, style churn outside touched files.
