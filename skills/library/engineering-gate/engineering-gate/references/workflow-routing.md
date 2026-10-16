# Workflow Routing

Use this table when a task matches multiple workflows.

The global `AGENTS.md` routing block is canonical for automatic routing. This file is a human-readable reference used after `engineering-gate` is loaded.

| Task type | Primary route | Notes |
| --- | --- | --- |
| New product idea, MVP, demand, PMF | `gstack-office-hours` | Validate the thesis before engineering polish. |
| Fuzzy feature request or backlog item | `gstack-spec` / `spec` | Produce acceptance criteria and non-goals. |
| Nontrivial implementation | `engineering-gate` | Run before edits. |
| Existing codebase onboarding | `engineering-gate` codebase intake | Map source authority before changing code. |
| Unclear bug or failure | `gstack-investigate` / `investigate` | Root cause before patch. |
| Architecture-sensitive plan | `gstack-plan-eng-review` / `plan-eng-review` | Use before implementation. |
| Visual/UI quality | `gstack-design-review` | Use design consultation only when direction is unresolved. |
| New/changed dependency | Socket dependency tools | Check quality/security before installing or relying on it. |
| Library/framework docs | Context7, then official docs | Use Exa to find docs when needed. |
| Web or app behavior QA | `gstack-qa`, `gstack-qa-only`, Playwright, iOS QA | Use concrete screenshots/flows when feasible. |
| Completed meaningful code change | `finalize-change` | Post-implementation gate. |
| Broad cleanup, TODO completion, migration, repository-wide refactor | `engineering-gate` cleanup rules | Inventory and classify before editing. |
| Routine tiny edit | No skill | Keep overhead proportional. |

Avoid:

- `gstack-autoplan` for routine feature work. Reserve it for broad planning with multiple dimensions.
- Generic public code-review skills when `thermos`, `gstack-review`, and repo-specific checks already cover the need.
- Multiple agents editing the same files without disjoint ownership.
