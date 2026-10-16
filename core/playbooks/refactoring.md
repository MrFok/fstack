# Refactoring

1. Pin the current behavior before structure moves. Use an existing behavioral check, characterization fixture, baseline replay, or equivalence harness at the public seam. Type/lint checks alone do not pin behavior.
2. Name the target shape and what becomes easier to understand. Consult the designated domain/design owner for changed concepts or interfaces. Split behavior changes or discovered bugs into an explicitly scoped follow-up.
3. Remove justified dead paths, then reshape in small steps with the pin green. Migrate every internal caller and remove replaced APIs/references in the same scoped change. Preserve public compatibility where the actual contract requires it.
4. Rerun the pin and relevant original-surface verification. Check every rename against actual code, strings, docs, and back-references. Keep coupled writes with one owner.
5. Run the scoped [Comment Sicko pass](../comment-review.md) while keeping the behavior pin green. Then use the final review owner. Report unchanged behavior evidence, structural improvement, removed paths, checks, and residual gaps. A diff that only adds indirection does not meet the refactoring goal.
