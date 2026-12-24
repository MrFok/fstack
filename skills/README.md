# Core skills

This working set comes from the inspected local skill inventory. Usage frequency has not been measured, so the list is grouped by responsibility rather than ranked. Authors, sources, and license status are in [CREDITS.md](CREDITS.md).

## Portable installation

One [installation](../docs/installation.md) includes every inventory name and an independent oracle-testing guide. The host sees fstack and oracle-testing. Ask fstack for a specialist by name or alias to open it on demand. The generated catalog travels with the package. The legacy mode alias, correction and comment-review workflows are accessible through fstack. Existing model and effort settings stay in place.

## Historical Windows entry points

| Skill | Purpose |
|---|---|
| `fstack` | Pick one workflow and verify the failure mode that matters. `poteto-mode` is a compatibility alias. |
| `poteto-help` | Explain the workflow without starting work. |
| `setup-pstack` | Choose the configured effort tier. |
| `correct` | Prevent a demonstrated recurring mistake. |
| `no-comments` | Run a dedicated review of changed comments or suppressions. |

These entry points and the [shared workflows](../docs/workflows.md) are tracked in this repo. Registration and invocation are described in [installation](../docs/installation.md).

## Engineering fundamentals

| Skill | Use it for |
|---|---|
| `engineering-gate` | Scope, acceptance criteria, risks, and a proportional verification plan. |
| `domain-modeling` | Precise terms, domain relationships, and decisions worth recording. |
| `codebase-design` | Module shape, interfaces, and test seams. |
| `tdd` | Behavioral failing-test, implementation, and refactoring slices. |
| `diagnosing-bugs` | A tight reproduction loop and causal investigation. |
| `finalize-change` | The complete change, requested behavior, standards, and proof. |
| `code-review` | A fixed comparison reviewed against standards and the originating spec. |
| `oracle-testing` | Implementation-blind conformance tests from an approved basis. |

The portable installer resolves [owner bindings](../adapters/codex/owners.json) to included guides. Only the historical migration depends on retained local owners.

## Research, writing, and verification

| Skills | Use them for |
|---|---|
| `research` | Primary-source investigation and supporting evidence. |
| `writing-for-agents` | Instructions that agents can follow. |
| `deslop`, `no-ai-slop` | Scoped code cleanup and direct prose. |
| `browse`, `qa`, `qa-only` | Real user journeys, screenshots, and defect evidence. |

The [complete source inventory](LIBRARY.md) lists all 73 bundled skill directories, dependencies, attribution and exclusions. Portable packaging uses the reviewed snapshot files and substitutes original portable workflows for both private-permission entries.

Select a skill for the work it adds. An entry in this inventory does not prove its driver works in every environment.

The separate [pstack catalog](PSTACK-CATALOG.md) lists all 54 pinned upstream skills and their coverage status. Use it to match a demonstrated gap after checking existing owners; it installs nothing.
