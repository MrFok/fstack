---
name: finalize-change
description: Review and verify a meaningful implementation against requested behavior and repository standards, adding specialist checks in proportion to risk. Use to finish features, fixes, or refactors; not for pre-implementation plan validation or trivial formatting.
---

# Finalize Change

Finalize the complete scoped change using the working agreement's risk-based
depth. Planning, implementation, and finalization are phases of one workflow;
they do not each require a new intake or approval. Reuse established scope,
acceptance criteria, risk evidence, and valid checks.

## Review and verify

1. Identify the authoritative workspace/VCS and recover the established change
   scope. For Git include branch, staged, unstaged, and relevant untracked work.
   For Perforce inspect the active changelist or named opened files. Preserve
   unrelated work and inspect the complete task diff, not just committed files.
2. Review two distinct questions: does the change satisfy the original request
   and acceptance criteria, and does it follow repo standards and improve code
   health? These can be assessed in one focused pass; record findings separately
   when that helps. Address validated defects and reject unrelated restructuring.
3. Remove introduced slop, duplication, dead code, and unnecessary complexity
   when justified. Use a dedicated cleanup skill only when it adds useful evidence.
4. Add specialist review for elevated risk, such as authentication, permissions,
   untrusted input, persistence/migrations, concurrency, feature gates, or broad
   architecture. Choose reviewers/checks with different purposes instead of
   repeating equivalent reviews. Sequential review is valid; workers are optional
   and follow the host's authorization and model policy.
5. Run relevant tests, build/lint/type checks, and functional verification.
   For user-visible changes, exercise the real browser/device/native flow when
   feasible. Use QA tools or skills that fit that environment. Report material
   limitations and the substitute evidence without overstating coverage.
6. Inspect the final scoped diff after fixes. Repeat checks invalidated by the
   edits, failures, or new concerns; retain valid previous evidence.
7. Confirm the original acceptance criteria and identify any requested behavior
   still incomplete. Do not silently leave placeholders, mocks, disabled checks,
   or unfinished paths in required behavior.

## Handoff

Report what changed, verification results, and material remaining risks. For a
complex change, PASS, PASS_WITH_RISK, or BLOCKED may help; ordinary work does not
need a fixed report template.

Publishing, pushing, submitting changelists, creating PRs, merging, or deployment
requires authorization for that action. Preserve authorization already given;
finalization alone does not grant it. Use forge-aware tools when authorized.
Missing optional skills do not remove the underlying review or verification duty.
Do not hardcode a model/vendor or silently reopen settled product design.
