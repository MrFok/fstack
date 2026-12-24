---
name: fstack
description: Use fstack when requested or when software changes risk breaking callers, data integrity, timing, retries, ordering or compatibility. Skip routine low-risk edits.
---

# fstack

Adapted from Lauren Tan's pstack. See [NOTICE](NOTICE.md) and [LICENSE](LICENSE).

For a named specialist, use [bindings](references/bindings.md) to find it. An explicit oracle test requires an approved specification and independent context.

Identify the outcome, what could break and how to tell. For routine edits, inspect the scoped diff and run the relevant check.

For consequential work, use one playbook:

- [Investigation](core/playbooks/investigation.md) for explaining a mechanism or recommending a change.
- [Bug fix](core/playbooks/bug-fix.md) for an observed defect.
- [Feature](core/playbooks/feature.md) for new or changed behavior.
- [Refactoring](core/playbooks/refactoring.md) for a structural change with behavior held constant.
- [Review](core/playbooks/review.md) for judging a scoped change.

For project onboarding, performance work, competing designs or unresolved high-risk assumptions, consult [focused checks](core/references/checks.md) as needed. For changes, trace the risk through real callers and side effects. Choose a focused behavioral check that would expose the failure. Reuse it at [final acceptance](core/verification.md#final-acceptance).

Read [bindings](references/bindings.md) only for a distinct unresolved risk. If a specialist is unavailable, continue with available evidence and flag any remaining gap. Use [runtime](references/runtime.md) for effort setup or authorized delegation.

Report the result, decisive evidence and material gaps.
