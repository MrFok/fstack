---
name: engineering-gate
description: Ground nontrivial engineering changes in repository evidence, acceptance criteria, risks, and a proportionate verification plan before implementation. Use for features, unfamiliar change surfaces, architecture, dependencies, and risky fixes; ordinary localized work needs only a focused check.
---

# Engineering Gate

Use this as the primary preparation workflow when the change needs one. Select
specialist checks for distinct risks; avoid stacking intake or planning workflows.
The working agreement determines the amount of planning, review, and verification.

## Choose the depth

- Localized, low-risk work: inspect nearby code and conventions, identify the
  relevant check, and proceed. A separate gate report is unnecessary.
- Work spanning interfaces or an unfamiliar surface: establish the behavior,
  affected interfaces, important invariants, and checks before editing. Share a
  short explanation of consequential assumptions and the verification approach.
- Authentication, migrations, concurrency, broad architecture, or difficult
  recovery: examine failure modes and rollback/recovery, and select focused
  specialist review and adverse-path verification.

Use a larger structured report only when the user requests it or the complexity
makes it useful. Omit inapplicable fields. Revisit planning when new evidence
changes the approach, rather than repeating the gate for every edit.

## Ground the change

1. Establish workspace and VCS boundaries. For Git, identify the relevant base
   and inspect branch, staged, unstaged, and task-relevant untracked changes.
   For Perforce, identify the client, stream/depot scope, changelist, and relevant
   have-state. If both exist, establish the authoritative system. For local work,
   name the affected files. Preserve unrelated changes and authorization boundaries.
2. Read applicable repo guidance, nearby implementation, relevant architecture
   decisions, and build/test configuration. Explore the change path deeply enough
   to explain its data/control flow; an unrelated directory inventory adds little.
3. State verifiable acceptance criteria for substantive behavior and identify
   affected interfaces, important edge cases, and invariants. Existing requirements
   and public interfaces can settle routine choices. Ask only when unresolved
   behavior or architecture materially changes the result.
4. Name the concrete commands or functional flows that establish correctness.
   Prefer existing public seams and tests. For a bug, reproduce the reported
   symptom when feasible; code inspection and instrumentation may be needed to
   construct the reproduction. Document evidence gaps without claiming a repro.
5. Plan checks proportional to failure risk: regression tests for behavior,
   integration checks for crossed boundaries, and relevant browser/device/native
   verification for user-visible changes. Run the cheapest useful baseline when
   feasible. Explain any material execution limitation and substitute evidence.

## Sources and dependencies

Repository evidence establishes repository facts. Use Context7 or primary
documentation for version-sensitive library behavior and Exa for external
discovery. Discover configured tools before treating them as unavailable.

When adding or changing dependencies, inspect manifests and imports, check the
package/version and compatibility, and use available dependency-risk tools.
If a tool is unavailable, use primary metadata/source and report the limitation.
Escalate unresolved consequential dependency risk; a missing optional tool alone
does not require a new approval stop for an otherwise grounded routine choice.

For broad cleanup, inventory and distinguish mechanical changes from product or
architectural decisions. Complete authorized mechanical work; do not silently
choose materially different behavior or architecture. Report unresolved items
with their effect and required decision.

## Composition and review

Use spec clarification for unresolved requirements, architectural review for
consequential design, and domain specialists for relevant risks. When debugging,
one diagnosis workflow can supply the reproduction and risk evidence here; do
not repeat its intake. Finish with complete scoped-diff review and verification.

Use the design, functionality, complexity, tests, naming, comments, style, and
documentation criteria in [references/engineering-standards.md](references/engineering-standards.md)
when useful. The target is improved code health, preserved intended behavior,
and credible verification evidence.
