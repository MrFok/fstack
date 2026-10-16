---
name: deslop
description: Remove AI-style code slop from the current scoped change while preserving behavior and local conventions. Use automatically after meaningful implementation and before final review, or when the user asks to deslop, clean up AI-generated code, remove excessive comments or defensive checks, eliminate type-escape casts, or make a diff match surrounding style.
---

# Deslop

Clean only the change made for the current task.

## Scope

1. Detect the version-control system before diffing.
2. Use the baseline captured for the task when available.
   - Git, including GitHub and Cursor Origin: inspect the branch diff plus staged, unstaged, and relevant untracked files.
   - Perforce: inspect files in the active numbered changelist, or the explicitly scoped opened files when no numbered changelist exists.
   - Other/no VCS: inspect only files changed for this task.
3. Preserve unrelated user changes.

## Cleanup

Compare each changed area with nearby human-written code and remove:

- comments a maintainer would not add or that restate the code
- defensive checks, fallbacks, or `try`/`catch` blocks that are abnormal for the trusted call path
- `any`, double assertions, or other casts used to bypass type errors
- unnecessary wrappers, helpers, branches, abstractions, or verbosity introduced by the change
- naming, formatting, and control-flow patterns inconsistent with the file

Prefer the smallest direct implementation that matches the surrounding code.

## Guardrails

- Preserve requested behavior, public contracts, and necessary validation at real trust boundaries.
- Do not redesign architecture, broaden scope, or reformat unrelated code.
- Resolve type problems correctly instead of hiding them with casts.
- Leave judgment-heavy changes for review when cleanup could alter semantics.
- Run the narrowest relevant check after any executable-code change.

## Output

Report only a one-to-three-sentence summary of what changed.
