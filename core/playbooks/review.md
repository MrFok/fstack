# Review

Adapted from upstream `interrogate`; upstream has no `review` playbook. This is a critique, not an auto-editing workflow.

1. Pin the exact comparison and intent from the request. Include the [complete scoped change](../references/version-control.md). Resolve the base and explain empty diffs. When intent matters, check the original change description or review request. Distinguish verified context from inferred intent and missing spec evidence from defects.
2. Check callers, types, correctness, security, test evidence, complexity and repository conventions. Use structured review for unresolved risks. Use an independent oracle only on explicit request with a clean approved basis.
3. Trace each suspected bug to an actual input/call chain. Reject hypothetical reachability, personal design preferences, unnecessary abstractions, and findings already ruled out by repository constraints. One concrete finding can matter more than reviewer agreement.
4. If authorized independent reviewers are useful, follow the execution adapter constraints; otherwise run lenses sequentially. No required multi-model panel. Inspect evidence yourself and consolidate duplicates.
5. Lead with actionable findings and file locations, or state when none remain. Include material uncertainty and verification gaps. Do not edit code, publish comments or submit a change or open a review without separate authorization.

For comment-specific review, use the [Comment Sicko policy](../comment-review.md) in report-only mode. Its recommendations do not authorize applying edits during a review request.
