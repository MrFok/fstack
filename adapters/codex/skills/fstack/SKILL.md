---
name: fstack
description: Use fstack when asked or when a software change has a concrete risk across interfaces, such as timeout or cancellation behavior, write ordering, retries, migrations, or caller compatibility. Routine localized edits use normal Codex verification.
---

# fstack

Adapted from Lauren Tan's pstack. See [NOTICE](NOTICE.md) and [LICENSE](LICENSE).

Name the requested outcome, the behavior that could break, and the evidence that would settle it. For straightforward work, inspect the scoped diff and run the relevant check. Stop there when that verifies the outcome.

For consequential work, use one playbook:

- [Investigation](core/playbooks/investigation.md) for explaining a mechanism or recommending a change.
- [Bug fix](core/playbooks/bug-fix.md) for an observed defect.
- [Feature](core/playbooks/feature.md) for new or changed behavior.
- [Refactoring](core/playbooks/refactoring.md) for a structural change with behavior held constant.
- [Review](core/playbooks/review.md) for judging a scoped change.

Trace the risky behavior through its real callers and side effects. Turn it into a focused check that could fail before the fix, such as the timeout error a caller receives, the state a consumer can read after a write, or what survives a retry. Reuse that evidence in the [final acceptance pass](core/verification.md#final-acceptance).

Load [bindings](references/bindings.md) only when a specialist covers a risk you have identified. Use its installed binding and the relevant guidance. If the binding is unavailable, continue with available evidence and report any verification gap. Read [runtime](references/runtime.md) for explicit effort setup or authorized delegation. Use the current session and existing authorization for ordinary work.

Report the outcome, the check that establishes it, and any remaining gap.
