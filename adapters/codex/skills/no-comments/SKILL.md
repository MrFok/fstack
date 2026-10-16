---
name: no-comments
description: Run the scoped Comment Sicko pass; report only for reviews and apply accepted findings only within an authorized code change.
---

# No comments

Adapted from Lauren Tan's pinned pstack `no-comments` and `comment-sicko`. See NOTICE.md and LICENSE.

Read the shared [comment-review policy](../poteto-mode/core/comment-review.md) and [runtime constraints](../poteto-mode/references/runtime.md). Pin the parent's changed-code scope. Use [the reviewer prompt](references/comment-sicko.md) and [Codex dispatch](references/dispatch.md). The reviewer reports only; it does not edit comments or application code.

A review request is read-only. In a feature, bug fix, or refactor, the existing change owner may apply accepted findings inside the authorized scope, preserving legal notices, public API contracts, required tooling directives, and verified external constraints. Any refactor must retain behavioral and original-surface proof. Keep the aggressive deletion and structural-fix standard; do not substitute a generic style cleanup.

Return the actual pass status, findings, keeps and evidence, accepted/rejected items, checks, and unresolved constraints. No repository-wide deletion, automatic PR, merge, deployment, extra model, or effort escalation is authorized by this skill.
