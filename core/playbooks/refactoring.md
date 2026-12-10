# Refactoring

1. Pin the current behavior before structure moves. Use an existing behavioral check, characterization fixture, baseline replay, or equivalence harness at the public seam. Type/lint checks alone do not pin behavior.
2. Name the target shape and what becomes easier to understand. Consult the designated domain/design owner for changed concepts or interfaces. Split behavior changes or discovered bugs into an explicitly scoped follow-up.
3. Remove justified dead paths, then reshape in small steps with the pin green. Migrate every internal caller and remove replaced APIs/references in the same scoped change. Preserve public compatibility where the actual contract requires it.
4. Complete [final acceptance](../verification.md#final-acceptance) using the original behavior check. Check renames against callers, strings, and documented entry points. Report the structural improvement, preserved behavior evidence, and any gap.
