# Workflows

Use normal host verification for straightforward work. For an explicit fstack request or a change with a concrete interface or failure-mode risk, choose one workflow. Reuse its scope and evidence through the task.

| Workflow | Result |
|---|---|
| [Investigation](../core/playbooks/investigation.md) | A cited explanation or recommendation, with no edits. |
| [Bug fix](../core/playbooks/bug-fix.md) | A reproduced defect, its cause, the smallest fix, and failing/passing evidence. |
| [Feature](../core/playbooks/feature.md) | Requested behavior, a clear data shape, proportional tests, and proof. |
| [Refactoring](../core/playbooks/refactoring.md) | Simpler structure with the original behavior held by a check. |
| [Review](../core/playbooks/review.md) | Findings against the exact change, with evidence and practical judgment. |
| [Correction](../core/correction.md) | A demonstrated recurring mistake prevented through structure or enforcement. |

For targeted design, performance, onboarding and independent review work, see [focused checks](../core/references/checks.md). Use [version-control guidance](../core/references/version-control.md) for Git or Perforce scope.

The [verification contract](../core/verification.md) covers the artifact, health check, user action, observed result, side effects, and cleanup. Report an unavailable driver or missing proof as a gap.

Check changed comments during [final acceptance](../core/verification.md#final-acceptance). The dedicated [comment review](../core/comment-review.md) is available when comments or suppressions need a closer look. The [pstack comparison](pstack-comparison.md) records upstream provenance and the local adaptation.
