# Workflows

Read the [principles](../core/principles.md), then choose one workflow. Reuse its scope and evidence through the task instead of starting a new intake at each stage.

| Workflow | Result |
|---|---|
| [Investigation](../core/playbooks/investigation.md) | A cited explanation or recommendation, with no edits. |
| [Bug fix](../core/playbooks/bug-fix.md) | A reproduced defect, its cause, the smallest fix, and failing/passing evidence. |
| [Feature](../core/playbooks/feature.md) | Requested behavior, a clear data shape, proportional tests, and proof. |
| [Refactoring](../core/playbooks/refactoring.md) | Simpler structure with the original behavior held by a check. |
| [Review](../core/playbooks/review.md) | Findings against the exact change, with evidence and practical judgment. |
| [Correction](../core/correction.md) | A demonstrated recurring mistake prevented through structure or enforcement. |

The [verification contract](../core/verification.md) covers the artifact, health check, user action, observed result, side effects, and cleanup. Report an unavailable driver or missing proof as a gap.

The [Comment Sicko pass](../core/comment-review.md) runs on scoped changed code before final review of a feature, bug fix or refactor. Review-only tasks receive findings without edits. The [pstack comparison](pstack-comparison.md) records the original source, host adaptations and remaining gaps.
