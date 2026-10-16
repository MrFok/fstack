# Engineering principles

Adapted from Lauren Tan's pstack. The repository's license and provenance identify the original source and local changes. These principles assume no particular agent, operating system, tool, model, or invocation syntax.

- **Model the domain.** Name the data shape and owner before logic. Resolve ambiguous terms against project evidence. Choose types, state machines, or tables when they remove invalid states or repeated branching.
- **Laziness protocol.** Keep the smallest justified change. Remove dead paths and migrate internal callers rather than preserving unnecessary old/new APIs. Judge structure by what callers and maintainers must understand.
- **Boundary discipline.** Parse external input where it enters; keep domain logic separate from framework wiring. Make repeated commands idempotent.
- **Fix root causes.** Treat a plausible cause as a hypothesis until evidence discriminates it. After two failed fixes sharing a premise, write down and test that premise before another fix.
- **Test behavior.** Derive expectations from approved behavior and observe public seams. A useful check catches a broken result and survives an internal refactor.
- **Prove it works.** Verify the actual artifact and original surface. A build, worker summary, or green proxy is partial evidence. Follow [verification](verification.md).
- **Sequence verifiable units.** Check each meaningful unit before building on it. Keep repeatable scripts when they make the work reviewable; avoid a framework for a one-off.
- **One owner for coupled writes.** Keep shared-file work with one owner. Separate independent write targets before parallelizing. Delegation follows the applicable authorization; parallel execution is not required.

Use one [playbook](playbooks/feature.md) appropriate to the task. Reuse established scope, risk, and evidence through preparation, implementation, and review. Scale checks to uncertainty, reversibility, and impact. A missing dependency or unsupported driver is a stated limitation, not permission to expand scope.

Existing user and project instructions govern actions. These workflows grant no authority for external actions or security changes. Report outcomes, consequential choices, checks actually run, and unresolved gaps. Distinguish observations, inferences, and untested claims.
