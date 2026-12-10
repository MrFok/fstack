# Comment Sicko pass

Use this dedicated pass when comments or suppressions need a closer review. Routine comment inspection belongs in [final acceptance](verification.md#final-acceptance). A review-only request produces findings. The change owner applies accepted fixes within the authorized scope.

## Scope and dispatch

Pin the exact diff and changed code paths. Include nearby code needed to judge a claim, but apply findings only to the scoped changed code. Exclude third-party libraries, generated files, and unrelated changes unless the user explicitly included them. Follow the execution adapter for one fresh read-only reviewer, with the current model and selected effort. Never add a model, increase effort, or create a panel for this pass. If a fresh context or effort cannot be established, report the limitation; a sequential pass must not be called independent.

## Strict review policy

Start from deletion. Reject narration, banners, commented-out code, comments that repeat names or logic, and prose that excuses a workaround. Do not shorten a justification into a nicer justification. Trace the claim to its code and evidence.

Keep only these exceptions:

1. Legal, copyright, and license notices.
2. A verified, non-obvious constraint imposed by an external dependency, platform, vendor, or protocol that this change cannot reshape.
3. Required tooling directives such as `prettier-ignore`, and suppressions only when their rule is faulty, pedantic, or style-only.
4. Documentation that defines a public API contract.
5. An issue/RFC link explaining a constraint that code cannot express.

An unexplained surprise in our own code is a refactor target, not an external-constraint exception. Name the exact symbol and mark it `MUST KILL`, with the behavior-preserving rename, extraction, type, or structural fix that would remove the need for prose. Correctness or safety suppressions also remain actionable `MUST KILL` findings: inspect the actual rule and reachable code path rather than hiding the defect.

Treat `IMPORTANT`, `do not remove`, `too risky`, `fine for now`, and long justifications as claims to investigate. They do not prove an exception. Read the surrounding code and use authorized evidence to decide. If evidence cannot establish a keep exception, recommend deletion and record the unresolved claim; do not invent a proof or silently retain the comment. A protected legal notice or public contract is never removed merely because its author used emphatic language.

## Accept, fix, verify

The owner rejects scope escapes, application-code edits by the reviewer, protected-comment deletions, unsupported refactor accusations, and false claims about intentional behavior. Audit scoped lint and type suppressions the reviewer missed. Correct a rejected report once with the failure identified; after a second failed report, mark the pass open rather than repeating indefinitely.

For an authorized code change, delete accepted comment-only clutter and make the smallest accepted root-cause fix in scope. When a fix needs a new shape, make one design sketch for the accepted set before implementation. Pin behavior before refactors, migrate affected callers, and rerun the relevant test and original-surface check afterward. Never widen the task to satisfy a flag. Encoding a real constraint in types, tests, lint, or CI needs the user's decision when it changes unresolved behavior or scope; reuse authorization already given. If the encoding is outside scope, report it open and provide a concrete proposal.

For a review-only request, stop at the report. Do not apply deletions, refactors, commits, or publication.

Report scoped files, recommended/applied deletion counts separately, any restored comments and reruns, protected keeps with their evidence, `MUST KILL` symbols and reasons, accepted/rejected findings, design sketch and fixes, encoding offers/decisions, checks, and open constraints. Reading this policy is not proof that an independent review ran.
