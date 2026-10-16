# Feature

1. Use the designated planning owner to establish approved behavior, scope, risks, and testable acceptance criteria. Inspect the existing subsystem before inventing a new shape.
2. Name the domain data shape and interface. Consult domain/design owners where the concepts or seams change; use small experiments when they can settle empirical uncertainty. Ask only for unresolved product choices that materially change the result. For UI animation/component inspiration, consult the [UI reference list](../references/ui-inspiration.md) only when relevant.
3. Choose a proportional implementation and verification sequence. Keep coupled writes with one owner. Delegate independent work only under the execution adapter and authorization; multiple designs/models are not mandatory.
4. Build a vertical slice and use the test owner for behavioral tests at approved public seams where useful. Verify each meaningful unit before the next. Preserve unrelated work and avoid speculative abstractions.
5. Prove the real acceptance journey with [verification](../verification.md). A green build is one check, not the whole feature proof.
6. Run the scoped [Comment Sicko pass](../comment-review.md), preserving its keep exceptions and verifying any accepted refactor. Then use the final review owner to assess requested behavior, standards, complete scoped diff, and focused risks. Fix validated defects, repeat invalidated checks, then report the outcome, choices, evidence, and open gaps. PRs/deployment require the user's authorization.
