---
name: poteto-mode
description: Run a scoped engineering task through an evidence-based pstack playbook when explicitly requested.
---

# Poteto mode for Codex

Adapted from Lauren Tan's pstack. See [NOTICE](NOTICE.md) and [LICENSE](LICENSE).

Read [bindings](references/bindings.md) and [runtime](references/runtime.md) before starting. Use the installed `bindings.local.json` to resolve retained owners. A missing required owner is a setup gap; report its exact name and continue independent work. Do not silently install another library.

Choose one internal playbook and read it completely:

| Task | Playbook |
|---|---|
| Explain, investigate, or recommend without edits | [Investigation](core/playbooks/investigation.md) |
| Reproduce and fix a defect | [Bug fix](core/playbooks/bug-fix.md) |
| Add or change behavior | [Feature](core/playbooks/feature.md) |
| Change structure while preserving behavior | [Refactoring](core/playbooks/refactoring.md) |
| Critique an exact change without editing | [Review](core/playbooks/review.md) |

For substantial work, track the chosen playbook's steps with the host plan tool, adding task-specific checks. Record an omitted step with a reason. Scale detail to risk; a trivial edit needs only a focused check. If no playbook fits, state the closest applicable process and its limits. This subset does not provide persistent modes or autonomous loops.

Read [shared principles](core/principles.md), then apply only what changes a decision for this task.

Before final review of scoped code changes, invoke the [no-comments pass](../no-comments/SKILL.md). Follow its shared strict policy and host dispatch; a review-only request produces findings without edits. The repository's `scripts/comment_scope.py` supports working-tree changes against HEAD only; use it for explicit dirty code paths when available. For a clean committed change or base-branch comparison, use read-only Git diff/file tools with the requested comparison base and target resolved to exact commits, and report that comparison. Do not pass clean committed files to the working-tree helper or treat its rejection as proof of an empty review. In an installed-only context without the helper, pin equivalent evidence with read-only Git/file tools and report that choice.

Existing user/repository instructions and authorization govern actions. This skill grants no permission to send messages, publish, open PRs, merge, deploy, change models/providers, read private history, or change security settings. Reuse authorization already given. Keep the chosen effort fixed; do not escalate automatically.

Report the result, consequential choices, checks actually run, and remaining gaps. Label measured facts, inferences, and untested claims accurately. Keep prose direct and comments limited to verified constraints or contracts.
