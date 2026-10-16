# Shareable skill source library

This repository bundles installed source snapshots, including supporting references, scripts and source assets. It does not infer usage frequency or claim every driver works on Windows. Instruction text is preserved with UTF-8/LF normalization; source hashes and published hashes are recorded in [inventory.json](inventory.json).

There are 73 skill directories: 24 from Matt Pocock, 45 from garrytan/gstack, one Peter Yang adaptation, one Cursor adaptation, and two local custom skills. Their 250 source files carry 219 accompanying license/permission, notice and provenance files. Five adapted entry points live separately under [the Codex adapter](../adapters/codex/skills/). The Windows installer installs only those five; it does not copy or activate this whole library.

The original sources for 71 directories are MIT licensed. `engineering-gate` and `finalize-change` have user-authorized private-repository copying permission only, with no author attribution, invented upstream source or public license. Their PERMISSION.md files take precedence over any inference from the root pstack license.

## Included sources

| Installed directory | Original attribution | Source reference | License or permission |
|---|---|---|---|
| [ask-matt](library/ask-matt/SKILL.md) | Matt Pocock | [upstream](https://github.com/mattpocock/skills/tree/49dd158d1076134a641b33efb035946536778336/skills/engineering/ask-matt) | [MIT original](library/ask-matt/LICENSE) |
| [code-review](library/code-review/SKILL.md) | Matt Pocock | [upstream](https://github.com/mattpocock/skills/tree/49dd158d1076134a641b33efb035946536778336/skills/engineering/code-review) | [MIT original](library/code-review/LICENSE) |
| [codebase-design](library/codebase-design/SKILL.md) | Matt Pocock | [upstream](https://github.com/mattpocock/skills/tree/49dd158d1076134a641b33efb035946536778336/skills/engineering/codebase-design) | [MIT original](library/codebase-design/LICENSE) |
| [deslop](library/deslop/SKILL.md) | Cursor | [upstream](https://github.com/cursor/plugins/tree/99743e9c151c8537cbbf1f98bb38f34ef3368453/cursor-team-kit/skills/deslop) | [MIT original](library/deslop/LICENSE) |
| [diagnosing-bugs](library/diagnosing-bugs/SKILL.md) | Matt Pocock | [upstream](https://github.com/mattpocock/skills/tree/49dd158d1076134a641b33efb035946536778336/skills/engineering/diagnosing-bugs) | [MIT original](library/diagnosing-bugs/LICENSE) |
| [domain-modeling](library/domain-modeling/SKILL.md) | Matt Pocock | [upstream](https://github.com/mattpocock/skills/tree/49dd158d1076134a641b33efb035946536778336/skills/engineering/domain-modeling) | [MIT original](library/domain-modeling/LICENSE) |
| [engineering-gate](library/engineering-gate/engineering-gate/SKILL.md) | Not attributed (local custom) | Local custom; no external provenance asserted | [Private repository only](library/engineering-gate/PERMISSION.md) |
| [finalize-change](library/finalize-change/SKILL.md) | Not attributed (local custom) | Local custom; no external provenance asserted | [Private repository only](library/finalize-change/PERMISSION.md) |
| [grill-me](library/grill-me/SKILL.md) | Matt Pocock | [upstream](https://github.com/mattpocock/skills/tree/49dd158d1076134a641b33efb035946536778336/skills/productivity/grill-me) | [MIT original](library/grill-me/LICENSE) |
| [grill-with-docs](library/grill-with-docs/SKILL.md) | Matt Pocock | [upstream](https://github.com/mattpocock/skills/tree/49dd158d1076134a641b33efb035946536778336/skills/engineering/grill-with-docs) | [MIT original](library/grill-with-docs/LICENSE) |
| [grilling](library/grilling/SKILL.md) | Matt Pocock | [upstream](https://github.com/mattpocock/skills/tree/49dd158d1076134a641b33efb035946536778336/skills/productivity/grilling) | [MIT original](library/grilling/LICENSE) |
| [gstack](library/gstack/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/.) | [MIT original](library/gstack/LICENSE) |
| [gstack-benchmark](library/gstack-benchmark/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/benchmark) | [MIT original](library/gstack-benchmark/LICENSE) |
| [gstack-benchmark-models](library/gstack-benchmark-models/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/benchmark-models) | [MIT original](library/gstack-benchmark-models/LICENSE) |
| [gstack-browse](library/gstack-browse/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/browse) | [MIT original](library/gstack-browse/LICENSE) |
| [gstack-canary](library/gstack-canary/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/canary) | [MIT original](library/gstack-canary/LICENSE) |
| [gstack-careful](library/gstack-careful/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/careful) | [MIT original](library/gstack-careful/LICENSE) |
| [gstack-claude](library/gstack-claude/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/claude) | [MIT original](library/gstack-claude/LICENSE) |
| [gstack-context-restore](library/gstack-context-restore/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/context-restore) | [MIT original](library/gstack-context-restore/LICENSE) |
| [gstack-context-save](library/gstack-context-save/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/context-save) | [MIT original](library/gstack-context-save/LICENSE) |
| [gstack-cso](library/gstack-cso/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/cso) | [MIT original](library/gstack-cso/LICENSE) |
| [gstack-design-consultation](library/gstack-design-consultation/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/design-consultation) | [MIT original](library/gstack-design-consultation/LICENSE) |
| [gstack-design-html](library/gstack-design-html/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/design-html) | [MIT original](library/gstack-design-html/LICENSE) |
| [gstack-design-review](library/gstack-design-review/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/design-review) | [MIT original](library/gstack-design-review/LICENSE) |
| [gstack-design-shotgun](library/gstack-design-shotgun/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/design-shotgun) | [MIT original](library/gstack-design-shotgun/LICENSE) |
| [gstack-devex-review](library/gstack-devex-review/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/devex-review) | [MIT original](library/gstack-devex-review/LICENSE) |
| [gstack-diagram](library/gstack-diagram/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/diagram) | [MIT original](library/gstack-diagram/LICENSE) |
| [gstack-document-generate](library/gstack-document-generate/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/document-generate) | [MIT original](library/gstack-document-generate/LICENSE) |
| [gstack-document-release](library/gstack-document-release/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/document-release) | [MIT original](library/gstack-document-release/LICENSE) |
| [gstack-freeze](library/gstack-freeze/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/freeze) | [MIT original](library/gstack-freeze/LICENSE) |
| [gstack-guard](library/gstack-guard/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/guard) | [MIT original](library/gstack-guard/LICENSE) |
| [gstack-health](library/gstack-health/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/health) | [MIT original](library/gstack-health/LICENSE) |
| [gstack-ios-clean](library/gstack-ios-clean/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/ios-clean) | [MIT original](library/gstack-ios-clean/LICENSE) |
| [gstack-ios-design-review](library/gstack-ios-design-review/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/ios-design-review) | [MIT original](library/gstack-ios-design-review/LICENSE) |
| [gstack-ios-fix](library/gstack-ios-fix/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/ios-fix) | [MIT original](library/gstack-ios-fix/LICENSE) |
| [gstack-ios-qa](library/gstack-ios-qa/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/ios-qa) | [MIT original](library/gstack-ios-qa/LICENSE) |
| [gstack-ios-sync](library/gstack-ios-sync/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/ios-sync) | [MIT original](library/gstack-ios-sync/LICENSE) |
| [gstack-learn](library/gstack-learn/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/learn) | [MIT original](library/gstack-learn/LICENSE) |
| [gstack-make-pdf](library/gstack-make-pdf/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/make-pdf) | [MIT original](library/gstack-make-pdf/LICENSE) |
| [gstack-office-hours](library/gstack-office-hours/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/office-hours) | [MIT original](library/gstack-office-hours/LICENSE) |
| [gstack-open-gstack-browser](library/gstack-open-gstack-browser/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/open-gstack-browser) | [MIT original](library/gstack-open-gstack-browser/LICENSE) |
| [gstack-pair-agent](library/gstack-pair-agent/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/pair-agent) | [MIT original](library/gstack-pair-agent/LICENSE) |
| [gstack-plan-ceo-review](library/gstack-plan-ceo-review/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/plan-ceo-review) | [MIT original](library/gstack-plan-ceo-review/LICENSE) |
| [gstack-plan-design-review](library/gstack-plan-design-review/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/plan-design-review) | [MIT original](library/gstack-plan-design-review/LICENSE) |
| [gstack-plan-devex-review](library/gstack-plan-devex-review/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/plan-devex-review) | [MIT original](library/gstack-plan-devex-review/LICENSE) |
| [gstack-plan-tune](library/gstack-plan-tune/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/plan-tune) | [MIT original](library/gstack-plan-tune/LICENSE) |
| [gstack-qa](library/gstack-qa/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/qa) | [MIT original](library/gstack-qa/LICENSE) |
| [gstack-qa-only](library/gstack-qa-only/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/qa-only) | [MIT original](library/gstack-qa-only/LICENSE) |
| [gstack-retro](library/gstack-retro/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/retro) | [MIT original](library/gstack-retro/LICENSE) |
| [gstack-scrape](library/gstack-scrape/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/scrape) | [MIT original](library/gstack-scrape/LICENSE) |
| [gstack-setup-browser-cookies](library/gstack-setup-browser-cookies/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/setup-browser-cookies) | [MIT original](library/gstack-setup-browser-cookies/LICENSE) |
| [gstack-setup-gbrain](library/gstack-setup-gbrain/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/setup-gbrain) | [MIT original](library/gstack-setup-gbrain/LICENSE) |
| [gstack-skillify](library/gstack-skillify/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/skillify) | [MIT original](library/gstack-skillify/LICENSE) |
| [gstack-sync-gbrain](library/gstack-sync-gbrain/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/sync-gbrain) | [MIT original](library/gstack-sync-gbrain/LICENSE) |
| [gstack-unfreeze](library/gstack-unfreeze/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/unfreeze) | [MIT original](library/gstack-unfreeze/LICENSE) |
| [gstack-upgrade](library/gstack-upgrade/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/upgrade) | [MIT original](library/gstack-upgrade/LICENSE) |
| [handoff](library/handoff/SKILL.md) | Matt Pocock | [upstream](https://github.com/mattpocock/skills/tree/49dd158d1076134a641b33efb035946536778336/skills/productivity/handoff) | [MIT original](library/handoff/LICENSE) |
| [implement](library/implement/SKILL.md) | Matt Pocock | [upstream](https://github.com/mattpocock/skills/tree/49dd158d1076134a641b33efb035946536778336/skills/engineering/implement) | [MIT original](library/implement/LICENSE) |
| [improve-codebase-architecture](library/improve-codebase-architecture/SKILL.md) | Matt Pocock | [upstream](https://github.com/mattpocock/skills/tree/49dd158d1076134a641b33efb035946536778336/skills/engineering/improve-codebase-architecture) | [MIT original](library/improve-codebase-architecture/LICENSE) |
| [no-ai-slop](library/no-ai-slop/SKILL.md) | Peter Yang | [upstream](https://github.com/petergyang/no-ai-slop/tree/000650b156983f5159695b441477f4e63b25dc85/skills/no-ai-slop) | [MIT original](library/no-ai-slop/LICENSE) |
| [prototype](library/prototype/SKILL.md) | Matt Pocock | [upstream](https://github.com/mattpocock/skills/tree/49dd158d1076134a641b33efb035946536778336/skills/engineering/prototype) | [MIT original](library/prototype/LICENSE) |
| [research](library/research/SKILL.md) | Matt Pocock | [upstream](https://github.com/mattpocock/skills/tree/49dd158d1076134a641b33efb035946536778336/skills/engineering/research) | [MIT original](library/research/LICENSE) |
| [setup-matt-pocock-skills](library/setup-matt-pocock-skills/SKILL.md) | Matt Pocock | [upstream](https://github.com/mattpocock/skills/tree/49dd158d1076134a641b33efb035946536778336/skills/engineering/setup-matt-pocock-skills) | [MIT original](library/setup-matt-pocock-skills/LICENSE) |
| [tdd](library/tdd/SKILL.md) | Matt Pocock | [upstream](https://github.com/mattpocock/skills/tree/49dd158d1076134a641b33efb035946536778336/skills/engineering/tdd) | [MIT original](library/tdd/LICENSE) |
| [teach](library/teach/SKILL.md) | Matt Pocock | [upstream](https://github.com/mattpocock/skills/tree/49dd158d1076134a641b33efb035946536778336/skills/productivity/teach) | [MIT original](library/teach/LICENSE) |
| [to-questionnaire](library/to-questionnaire/SKILL.md) | Matt Pocock | [upstream](https://github.com/mattpocock/skills/tree/49dd158d1076134a641b33efb035946536778336/skills/productivity/to-questionnaire) | [MIT original](library/to-questionnaire/LICENSE) |
| [to-spec](library/to-spec/SKILL.md) | Matt Pocock | [upstream](https://github.com/mattpocock/skills/tree/49dd158d1076134a641b33efb035946536778336/skills/engineering/to-spec) | [MIT original](library/to-spec/LICENSE) |
| [to-tickets](library/to-tickets/SKILL.md) | Matt Pocock | [upstream](https://github.com/mattpocock/skills/tree/49dd158d1076134a641b33efb035946536778336/skills/engineering/to-tickets) | [MIT original](library/to-tickets/LICENSE) |
| [triage](library/triage/SKILL.md) | Matt Pocock | [upstream](https://github.com/mattpocock/skills/tree/49dd158d1076134a641b33efb035946536778336/skills/engineering/triage) | [MIT original](library/triage/LICENSE) |
| [wait-what](library/wait-what/SKILL.md) | Matt Pocock | [upstream](https://github.com/mattpocock/skills/tree/49dd158d1076134a641b33efb035946536778336/skills/productivity/wait-what) | [MIT original](library/wait-what/LICENSE) |
| [wayfinder](library/wayfinder/SKILL.md) | Matt Pocock | [upstream](https://github.com/mattpocock/skills/tree/49dd158d1076134a641b33efb035946536778336/skills/engineering/wayfinder) | [MIT original](library/wayfinder/LICENSE) |
| [wizard](library/wizard/SKILL.md) | Matt Pocock | [upstream](https://github.com/mattpocock/skills/tree/49dd158d1076134a641b33efb035946536778336/skills/engineering/wizard) | [MIT original](library/wizard/LICENSE) |
| [writing-for-agents](library/writing-for-agents/SKILL.md) | Matt Pocock | [upstream](https://github.com/mattpocock/skills/tree/49dd158d1076134a641b33efb035946536778336/skills/productivity/writing-for-agents) | [MIT original](library/writing-for-agents/LICENSE) |

## Local adaptations and permissions

Peter Yang's `no-ai-slop` is referenced at `000650b156983f5159695b441477f4e63b25dc85` (plugin 1.0.6). The installed SKILL.md changes one editing instruction, and eval.md adds a direct self-check item with list renumbering. Both installed adaptations remain intact; neither is claimed byte-identical to the pinned originals.

`deslop` is credited to Cursor Team Kit 1.2.0 at `99743e9c151c8537cbbf1f98bb38f34ef3368453`. The installed file is a substantially rewritten adaptation with VCS scope and added guardrails. Its original-source reference is supported by the identified origin and matching cleanup categories, not an exact file match. No additional author attribution is asserted. The actual Cursor MIT notice is retained.

The two custom copies preserve their available instruction/reference files and embedded notices. Packaging caches were omitted. All four additions were checked for personal Windows paths and confidential markers; none needed replacements. Source and published fingerprints identify the exact local adaptations. These additions do not replace installed owners or alter model, provider, permission or security settings.

## Dependencies and deduplication

All available source files under each eligible installed directory were copied, including its references and scripts. Local Markdown file references resolve. Runtime paths, shell commands, executable references and network services need separate execution validation; link closure is not driver proof. Original library instructions retain their host/OS assumptions and do not override this repository's authorization or fixed-effort policy.

The gstack browse runtime depends on an external executable/server and browser setup. Installed compiled files under `browse/dist/` and executable/library bytecode files were excluded; this source snapshot alone cannot run those drivers. Provision any required runtime from its original project as a separately reviewed setup step. No runtime, community package or dependency was installed for this publication. The retained browser/design installation was left intact.

The older nested gstack upgrade entry was deduplicated in favor of the separately bundled `gstack-upgrade` directory. Four previously installed adapted entries were not copied again; their maintained source is in `adapters/codex/skills`. The newly added fifth entry is also maintained there. The nine retired gstack engineering directories remain in the external reversible backup and were not republished as active alternatives.

Each upstream-derived directory's `PROVENANCE.json` identifies the reference and the installed-snapshot caveat. The two local custom directories instead record private-repository permission without an external source or author attribution. The reference revision establishes attribution; it does not assert every locally adapted file equals that upstream commit. Files under `agents/` remain source metadata in the library, separate from the agent-agnostic core.

## Excluded installed directories

There are 23 recorded non-confidential exclusions: 17 unresolved provenance cases, two host-managed directories and four deduplicated adapter copies.

| Directory | Reason |
|---|---|
| `.system` | host-managed platform content |
| `animation-vocabulary` | source/license ownership not established; retained locally only |
| `codex-primary-runtime` | host-managed platform content |
| `correct` | already represented by tracked core/adapter source; no duplicate installed copy |
| `creating-codebase-mem` | source/license ownership not established; retained locally only |
| `delegate-coding-pilot` | source/license ownership not established; retained locally only |
| `evaluation-harness` | source/license ownership not established; retained locally only |
| `literature-review` | source/license ownership not established; retained locally only |
| `literature-search-arxiv` | source/license ownership not established; retained locally only |
| `literature-search-openalex` | source/license ownership not established; retained locally only |
| `logging-best-practices` | source/license ownership not established; retained locally only |
| `oracle-testing` | source/license ownership not established; retained locally only |
| `poteto-help` | already represented by tracked core/adapter source; no duplicate installed copy |
| `poteto-mode` | already represented by tracked core/adapter source; no duplicate installed copy |
| `resolving-merge-conflicts` | source/license ownership not established; retained locally only |
| `scienceskillscommon` | source/license ownership not established; retained locally only |
| `setup-pstack` | already represented by tracked core/adapter source; no duplicate installed copy |
| `thermo-nuclear-code-quality-review` | source/license ownership not established; retained locally only |
| `thermo-nuclear-review` | source/license ownership not established; retained locally only |
| `thermos` | source/license ownership not established; retained locally only |
| `updating-codebase-mem` | source/license ownership not established; retained locally only |
| `using-codebase-mem` | source/license ownership not established; retained locally only |
| `validate-plan` | source/license ownership not established; retained locally only |

One confidential local skill remains excluded without its identity, paths, contents or assets. Plugin caches were not inspected or copied; their redistribution terms require separate review. No credentials, auth files, private session/history storage or unrelated personal data were inspected for publication.

`oracle-testing` remains an unresolved local owner. For `logging-best-practices`, metadata names an author and MIT, but a complete redistributable source/license record for the installed copy was not established. The remaining unresolved entries likewise stay local until provenance or appropriate permission is established.
