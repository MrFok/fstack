# Windows pstack overlap audit

Status: preinstallation inspection and scoped retirement plan. Installation evidence and backups remain machine-local.

## Boundaries

Use Lauren Tan's original [pstack in cursor/plugins](https://github.com/cursor/plugins/tree/99743e9c151c8537cbbf1f98bb38f34ef3368453/pstack). The entry points are `setup-pstack`, `poteto-mode`, `poteto-help`, and `correct`. The original revision, license, and selected source hashes are recorded in the provenance files.

The shared repository should contain sanitized core skills, upstream provenance, Windows scripts, fixtures, and update/rollback instructions. It must not contain a copy of the user's Codex home or working agreement. Resolve the user's home and Codex home at runtime; do not commit machine paths. Mac installation is deferred.

## Installed evidence

- 54 top-level `gstack*` directories contain skills. `gstack/gstack-upgrade/SKILL.md` is an additional nested entry point.
- The `gstack` directory contains `bin`, `browse`, `review`, `gstack-upgrade`, `ETHOS.md`, and its browser-facing `SKILL.md`. It is shared runtime material, not an engineering-only package.
- `engineering-gate` is installed at the nested path `engineering-gate/engineering-gate/SKILL.md`; do not assume every skill is directly below its named directory.
- Existing domain, TDD, diagnosis, review, and finalization owners have usable local instructions. Preserve their files and supporting references.
- Installed CLI reports `codex-cli 0.162.1`. This is CLI evidence only; desktop settings, active profiles, and child effort remain unverified.
- No local skill `AGENTS.md` files were found. Applicable home-level working agreements were read but are not copied here.

The ignored local audit inventory records directory names, skill names, descriptions, and SHA-256 hashes of the 54 top-level entry files. It is local installation evidence, not shared configuration.

## Exact proposed retirement allowlist

These are paths relative to the active user skill root. Move complete named directories into an external, timestamped backup only after the replacement and dependency checks pass.

| Directory | Replacement owner | Reason |
|---|---|---|
| `gstack-autoplan` | `poteto-mode` with retained `engineering-gate` / `validate-plan` | Duplicate engineering orchestration; avoid automatic stacked reviews. |
| `gstack-plan-eng-review` | Retained `engineering-gate`, `codebase-design`, `validate-plan` | Existing scoped preparation and plan validation cover this stage. |
| `gstack-investigate` | Retained `diagnosing-bugs`, pstack bug playbook | One diagnosis loop per bug. |
| `gstack-review` | Retained `code-review` and `finalize-change` | One evidence-based review/finalization owner. |
| `gstack-spec` | Retained `engineering-gate`, pstack scoped task routing | Establish acceptance criteria locally; keep issue creation explicitly authorized. |
| `gstack-ship` | Retained `finalize-change`, host forge tools when authorized | Avoid automatic version bumps, pushes, and deployment routing. |
| `gstack-land-and-deploy` | Host forge/deployment tools when expressly requested | Avoid automatic merge/deployment workflow. |
| `gstack-landing-report` | No replacement needed | Companion dashboard for the retired ship/version-slot workflow. |
| `gstack-setup-deploy` | No replacement needed | Companion configuration writer for the retired deployment workflow. Preserve existing deployment settings. |

This list intentionally excludes `gstack-health`: its dashboard is distinct from pstack routing. Broader product/CEO planning, benchmarks, retrospectives, documentation, memory tools, and platform-specific utilities are outside this engineering replacement.

## Preserve explicitly

- Browser runtime and browser workflows: `gstack`, `gstack-browse`, `gstack-open-gstack-browser`, `gstack-qa`, `gstack-qa-only`, `gstack-scrape`, `gstack-skillify`, `gstack-pair-agent`, `gstack-setup-browser-cookies`, `gstack-canary`, and `gstack-benchmark`. Do not run browser or cookie tools during this adaptation.
- Design tools: `gstack-design-consultation`, `gstack-design-html`, `gstack-design-review`, `gstack-design-shotgun`, `gstack-plan-design-review`, `gstack-devex-review`, `gstack-plan-devex-review`, `gstack-diagram`, `interface-craft`, and `animation-vocabulary`.
- Security/scope helpers: `gstack-careful`, `gstack-freeze`, `gstack-unfreeze`, `gstack-guard`, and `gstack-cso`. Do not execute their procedures or alter permission/security configuration.
- All non-allowlisted skills, including domain/TDD/oracle/review/diagnosis/finalization owners, remain byte-for-byte unchanged unless a later source mapping identifies an authorized minimal binding repair.
- Existing models, providers, credentials, permissions, security settings, and default configuration remain unchanged. Do not read auth files or session/history stores.

## Binding and compatibility risks

1. Retained gstack entry files repeat a common preamble that routes architecture, bugs, reviews, specs, and shipping to retired commands. This appears in browser/design skills too. Removing nine directories alone does not eliminate stale routing. Prefer one higher-priority, scoped compatibility rule in the adapted router; do not rewrite dozens of preserved skills or install nine replacement stub skills merely to silence references. Validate the retained workflows do not require removed files for their actual operation. If a mandatory dependency exists, leave that specific directory active until repaired.
2. `validate-plan/SKILL.md` has an optional `gstack-plan-eng-review` relationship entry. Record the redirect in the binding map; its required three-lens workflow remains local and independent.
3. `code-review` requires a fixed comparison point and describes two parallel reviewers. The adapter must respect missing-spec handling, host delegation authorization, and effective child effort. Do not imply it is an unrestricted automatic review step.
4. `oracle-testing` requires an isolated implementation-blind context. Keep it opt-in; never claim independent-oracle verification from ordinary code-informed checks.
5. `thermos` is manual-only and references Cursor-style subagent types. Preserve it; do not bind pstack default routing to it.
6. gstack upgrade scripts may recreate retired skills. No upgrades run during this task. Document that any future gstack upgrade requires rechecking the retirement allowlist.
7. Retained `to-spec` instructs publication to the issue tracker and a fixed extensive template. Keep it available for explicit requests but do not bind automatic pstack requirements gathering to it. `engineering-gate` can establish scope and acceptance criteria without publishing.

## Installation acceptance criteria

- Pin the upstream original revision and retain its actual MIT license and attribution before distributing derived content. No community port or package dependency.
- Four entry skills only; every included source reference resolves locally or has an explicit retained-owner binding. No dormant automation pack or history-mining access.
- Setup asks for `small`, `medium`, or `large`; effective reasoning effort is respectively `medium`, `high`, or `xhigh`. No unlimited tier or automatic maximum escalation.
- Verify actual installed Codex profile syntax and child-agent override behavior before generating settings. A label in a skill is not enforcement. Preserve current model/provider defaults and security configuration.
- Stage changes first, review complete scoped diffs, validate static source closure and safe local fixtures, then apply only the allowlist and new adapter files. No paid evaluations, benchmarks, auto-merge, scheduling, or repository publication.
- Backups and evidence stay outside active skill discovery and outside the versioned shared core. Compare before/after hashes for preserved files and retain a local transaction manifest.
- Rollback restores only manifest-listed retired paths and removes/reverts only adapter-owned installed files. Refuse conflicts rather than overwriting later user edits.

## Current limitations

The selected original source was fetched from the pinned commit through approved public read-only downloads; no downloaded code was executed. Default configuration was not read or edited. The CLI version command emitted access warnings for its own temporary alias cleanup; version output succeeded. CLI configuration layering, child effort, and desktop activation are separate claims; see the compatibility document for checks and limits. Static closure checks establish file availability, not the behavior of a real browser/app driver.
