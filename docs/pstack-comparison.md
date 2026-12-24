# Relationship to pstack

Both projects package engineering guidance and workflows for an agent host. Neither replaces that host's model runtime, permission system, or execution engine. This repository is Ricky Fok's curated working set: a shared core, separate execution adapters, and a source library of shareable installed skills.

The reference is Lauren Tan's original pstack v0.15.25 at the [pinned revision](provenance.md). The table describes the historical Windows implementation. The [portable release](installation.md) adds a shared skills directory, on-demand guides and a standalone oracle workflow. Native macOS and Cursor usage await live validation.

| Area | Original pstack | This repository |
|---|---|---|
| Principles | Dedicated principle skills | Shared core guidance, read as needed |
| Task routing | Cursor mode, skills and specialist agents | Selective `fstack` routing and five playbooks. `poteto-mode` resolves to `fstack`. |
| Investigation, feature, bug fix, refactoring | Detailed playbooks and delegated specialists | Selected playbook steps, retained specialist owners and proportionate local checks |
| Review | Interrogate, review lenses and lead judgment | Exact-change review playbook; retained review/oracle owners |
| Comment review | `no-comments` dispatches `comment-sicko`, with structural encoding follow-through | Strict shared policy, explicit wrapper, read-only reviewer, scoped owner fixes and behavioral proof |
| Correction | Structural correction and history-driven context | Current authorized conversation and repository evidence; no private-history mining |
| Setup and effort | Cursor settings and model/agent routing | Effort-only profiles; small=medium, medium=high, large=xhigh; existing models/providers unchanged |
| Execution | Cursor-specific dispatch and modes | Codex adapter; one verified read-only same-model/effort worker when supported, otherwise a labeled sequential pass |
| Shipping and loops | Upstream shipping, orchestration, babysitting and other automation workflows | No automatic external action, merge, deployment or persistent loop |

This is not full pstack parity. The original standalone `how`, `why`, `architect`, `arena`, `swarm`, full `interrogate`, orchestration/babysitting, shipping, evaluation and authoring workflows are not implemented as equivalent entry points. Some concepts appear in the core or retained skills; overlap is not proof of equivalence. The copied source library also does not activate or port those drivers.

## Comment Sicko adaptation

The exact original [agent](../skills/upstream/pstack/comment-sicko.md) and [skill](../skills/upstream/pstack/no-comments.md) are preserved with their MIT license. Their source hashes are in the lockfile. They are reference data, not registered instructions.

The adapted pass keeps the aggressive deletion baseline, five keep categories, investigation of suspicious justifications, and `MUST KILL` findings for own-code surprises and correctness/safety suppressions. It retains the original opening and reviewer character. It does not reduce the pass to generic cleanup.

Host-specific changes replace Cursor `Task`/agent types with documented Codex dispatch. The reviewer never writes; the owner accepts or rejects findings against the scoped diff and protected exceptions. A review-only task stops at findings. An authorized code-change task applies accepted scoped fixes, pins behavior before refactors and verifies the original surface afterward. Consequential new encodings reuse existing authorization or remain concrete open proposals when outside scope. Rejected reports get one correction attempt, then remain open.

[`comment_scope.py`](../scripts/comment_scope.py) emits a read-only packet for explicit first-party working-tree changes against HEAD, including the HEAD, diff, content and hashes. It never deletes comments. It rejects clean committed files, unchanged paths, traversal, links, known generated/vendor directories and generated-file markers. For committed changes or base-branch review, use read-only Git diff/file tools and record the exact resolved base and target commits; the working-tree helper is not the driver for that comparison. These checks support the reviewer; they cannot prove every vendor/generated file is labeled or that an LLM will judge comments correctly. No new model turn was used to test this integration.
