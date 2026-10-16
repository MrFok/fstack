# Codex dispatch

Use the current host's documented spawn API, not Cursor `Task` or `subagent_type`. This repository does not register a new model or alter existing custom-agent definitions.

1. Verify the active effort matches the selected tier and that the available spawn mechanism can preserve the current model and effort. Do not use a custom role that overrides them. If this cannot be verified, keep execution in-process and label the pass sequential, not independent.
2. For an authorized fresh reviewer, spawn exactly one read-only worker. Supply absolute pointers to this skill's reviewer prompt and the shared policy, the pinned diff and scoped paths, evidence boundaries, and the instruction that it must not write or delegate. Use the host's read-only capability when available; otherwise keep this pass in-process rather than claiming enforced isolation.
3. On hosts exposing `collaboration.spawn_agent`, use its actual `message` and `task_name` fields. Use inherited model/effort only when verified; do not invent a `comment-sicko` agent type or change models to make dispatch work. Other Codex clients may expose a different spawn schema: discover it first.
4. The parent reviews each finding against the code and keep exceptions, checks the reviewer made no changes, and owns any accepted edits. A review-only request stops before edits. Budget/driver/isolation limits remain explicit.

The policy is intentionally stricter than generic cleanup. Differences from upstream are the host dispatch, explicit read-only reviewer ownership, and proportionate authorization for consequential encodings. The upstream definitions are preserved as source under `skills/upstream/pstack` in the repository; they are not automatically executed.
