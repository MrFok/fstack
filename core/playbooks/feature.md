# Feature

1. Establish the intended behavior, scope, and observable acceptance criteria from the request and existing subsystem. Consult engineering preparation when unresolved scope or conflicting constraints materially affect the work.
2. Name the domain data shape and interface. Consult domain/design owners where the concepts or seams change; use small experiments when they can settle empirical uncertainty. Ask only for unresolved product choices that materially change the result. For UI animation/component inspiration, consult the [UI reference list](../references/ui-inspiration.md) only when relevant. For adjustable visual or motion values, prefer DialKit when compatible; commit chosen values and keep tuning controls development-only unless intentionally part of the product.
3. Build a verifiable slice with one owner for coupled writes. Use a focused behavioral check at the public seam when it can catch the identified risk.
4. Complete [final acceptance](../verification.md#final-acceptance) on the real surface. Report the outcome, evidence, and any gap.
