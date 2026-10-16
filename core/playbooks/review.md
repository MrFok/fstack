# Review

Adapted from upstream `interrogate`; upstream has no `review` playbook. This is a critique, not an auto-editing workflow.

1. Pin the exact comparison and intent from the request. Include relevant staged, unstaged, and untracked work when in scope. Confirm the base resolves and understand empty diffs before reviewing. Separate missing spec evidence from an implementation defect.
2. Use the designated final review owner for the scoped diff and relevant surrounding callers/types. Assess correctness/security, root causes, structural fit, behavior/test evidence, complexity, and repository standards as distinct lenses. The independent-oracle owner applies only when explicitly requested with a clean approved basis.
3. Trace each suspected bug to an actual input/call chain. Reject hypothetical reachability, personal design preferences, unnecessary abstractions, and findings already ruled out by repository constraints. One concrete finding can matter more than reviewer agreement.
4. If authorized independent reviewers are useful, follow the execution adapter constraints; otherwise run lenses sequentially. No required multi-model panel. Inspect evidence yourself and consolidate duplicates.
5. Classify findings as act on, consider, noted, or dismissed with a reason. Lead with actionable findings and file locations; include intent, review scope, material disagreements, and verification gaps. Report no actionable findings when appropriate. Do not change code, publish comments, or open a PR unless separately requested.

For comment-specific review, use the [Comment Sicko policy](../comment-review.md) in report-only mode. Its recommendations do not authorize applying edits during a review request.
