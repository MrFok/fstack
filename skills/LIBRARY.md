# Shareable skill source library

This repository bundles the actual shareable installed source snapshots, including supporting references, scripts and source assets. It does not infer usage frequency or claim every driver works on Windows. Instruction text is preserved with UTF-8/LF normalization; source hashes and published hashes are recorded in [inventory.json](inventory.json).

There are 69 skill directories: 24 from Matt Pocock and 45 from garrytan/gstack. Their 241 source files carry 207 accompanying license, attribution and provenance files. Five adapted entry points live separately under [the Codex adapter](../adapters/codex/skills/). The Windows installer installs only those five; it does not copy or activate this whole library.

## Included sources

| Installed directory | Author | Source path at reference revision | License |
|---|---|---|---|
| [ask-matt](library/ask-matt/SKILL.md) | Matt Pocock | [upstream](https://github.com/mattpocock/skills/tree/49dd158d1076134a641b33efb035946536778336/skills/engineering/ask-matt) | [MIT](library/ask-matt/LICENSE) |
| [code-review](library/code-review/SKILL.md) | Matt Pocock | [upstream](https://github.com/mattpocock/skills/tree/49dd158d1076134a641b33efb035946536778336/skills/engineering/code-review) | [MIT](library/code-review/LICENSE) |
| [codebase-design](library/codebase-design/SKILL.md) | Matt Pocock | [upstream](https://github.com/mattpocock/skills/tree/49dd158d1076134a641b33efb035946536778336/skills/engineering/codebase-design) | [MIT](library/codebase-design/LICENSE) |
| [diagnosing-bugs](library/diagnosing-bugs/SKILL.md) | Matt Pocock | [upstream](https://github.com/mattpocock/skills/tree/49dd158d1076134a641b33efb035946536778336/skills/engineering/diagnosing-bugs) | [MIT](library/diagnosing-bugs/LICENSE) |
| [domain-modeling](library/domain-modeling/SKILL.md) | Matt Pocock | [upstream](https://github.com/mattpocock/skills/tree/49dd158d1076134a641b33efb035946536778336/skills/engineering/domain-modeling) | [MIT](library/domain-modeling/LICENSE) |
| [grill-me](library/grill-me/SKILL.md) | Matt Pocock | [upstream](https://github.com/mattpocock/skills/tree/49dd158d1076134a641b33efb035946536778336/skills/productivity/grill-me) | [MIT](library/grill-me/LICENSE) |
| [grill-with-docs](library/grill-with-docs/SKILL.md) | Matt Pocock | [upstream](https://github.com/mattpocock/skills/tree/49dd158d1076134a641b33efb035946536778336/skills/engineering/grill-with-docs) | [MIT](library/grill-with-docs/LICENSE) |
| [grilling](library/grilling/SKILL.md) | Matt Pocock | [upstream](https://github.com/mattpocock/skills/tree/49dd158d1076134a641b33efb035946536778336/skills/productivity/grilling) | [MIT](library/grilling/LICENSE) |
| [gstack](library/gstack/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/.) | [MIT](library/gstack/LICENSE) |
| [gstack-benchmark](library/gstack-benchmark/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/benchmark) | [MIT](library/gstack-benchmark/LICENSE) |
| [gstack-benchmark-models](library/gstack-benchmark-models/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/benchmark-models) | [MIT](library/gstack-benchmark-models/LICENSE) |
| [gstack-browse](library/gstack-browse/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/browse) | [MIT](library/gstack-browse/LICENSE) |
| [gstack-canary](library/gstack-canary/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/canary) | [MIT](library/gstack-canary/LICENSE) |
| [gstack-careful](library/gstack-careful/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/careful) | [MIT](library/gstack-careful/LICENSE) |
| [gstack-claude](library/gstack-claude/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/claude) | [MIT](library/gstack-claude/LICENSE) |
| [gstack-context-restore](library/gstack-context-restore/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/context-restore) | [MIT](library/gstack-context-restore/LICENSE) |
| [gstack-context-save](library/gstack-context-save/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/context-save) | [MIT](library/gstack-context-save/LICENSE) |
| [gstack-cso](library/gstack-cso/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/cso) | [MIT](library/gstack-cso/LICENSE) |
| [gstack-design-consultation](library/gstack-design-consultation/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/design-consultation) | [MIT](library/gstack-design-consultation/LICENSE) |
| [gstack-design-html](library/gstack-design-html/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/design-html) | [MIT](library/gstack-design-html/LICENSE) |
| [gstack-design-review](library/gstack-design-review/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/design-review) | [MIT](library/gstack-design-review/LICENSE) |
| [gstack-design-shotgun](library/gstack-design-shotgun/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/design-shotgun) | [MIT](library/gstack-design-shotgun/LICENSE) |
| [gstack-devex-review](library/gstack-devex-review/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/devex-review) | [MIT](library/gstack-devex-review/LICENSE) |
| [gstack-diagram](library/gstack-diagram/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/diagram) | [MIT](library/gstack-diagram/LICENSE) |
| [gstack-document-generate](library/gstack-document-generate/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/document-generate) | [MIT](library/gstack-document-generate/LICENSE) |
| [gstack-document-release](library/gstack-document-release/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/document-release) | [MIT](library/gstack-document-release/LICENSE) |
| [gstack-freeze](library/gstack-freeze/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/freeze) | [MIT](library/gstack-freeze/LICENSE) |
| [gstack-guard](library/gstack-guard/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/guard) | [MIT](library/gstack-guard/LICENSE) |
| [gstack-health](library/gstack-health/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/health) | [MIT](library/gstack-health/LICENSE) |
| [gstack-ios-clean](library/gstack-ios-clean/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/ios-clean) | [MIT](library/gstack-ios-clean/LICENSE) |
| [gstack-ios-design-review](library/gstack-ios-design-review/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/ios-design-review) | [MIT](library/gstack-ios-design-review/LICENSE) |
| [gstack-ios-fix](library/gstack-ios-fix/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/ios-fix) | [MIT](library/gstack-ios-fix/LICENSE) |
| [gstack-ios-qa](library/gstack-ios-qa/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/ios-qa) | [MIT](library/gstack-ios-qa/LICENSE) |
| [gstack-ios-sync](library/gstack-ios-sync/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/ios-sync) | [MIT](library/gstack-ios-sync/LICENSE) |
| [gstack-learn](library/gstack-learn/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/learn) | [MIT](library/gstack-learn/LICENSE) |
| [gstack-make-pdf](library/gstack-make-pdf/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/make-pdf) | [MIT](library/gstack-make-pdf/LICENSE) |
| [gstack-office-hours](library/gstack-office-hours/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/office-hours) | [MIT](library/gstack-office-hours/LICENSE) |
| [gstack-open-gstack-browser](library/gstack-open-gstack-browser/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/open-gstack-browser) | [MIT](library/gstack-open-gstack-browser/LICENSE) |
| [gstack-pair-agent](library/gstack-pair-agent/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/pair-agent) | [MIT](library/gstack-pair-agent/LICENSE) |
| [gstack-plan-ceo-review](library/gstack-plan-ceo-review/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/plan-ceo-review) | [MIT](library/gstack-plan-ceo-review/LICENSE) |
| [gstack-plan-design-review](library/gstack-plan-design-review/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/plan-design-review) | [MIT](library/gstack-plan-design-review/LICENSE) |
| [gstack-plan-devex-review](library/gstack-plan-devex-review/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/plan-devex-review) | [MIT](library/gstack-plan-devex-review/LICENSE) |
| [gstack-plan-tune](library/gstack-plan-tune/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/plan-tune) | [MIT](library/gstack-plan-tune/LICENSE) |
| [gstack-qa](library/gstack-qa/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/qa) | [MIT](library/gstack-qa/LICENSE) |
| [gstack-qa-only](library/gstack-qa-only/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/qa-only) | [MIT](library/gstack-qa-only/LICENSE) |
| [gstack-retro](library/gstack-retro/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/retro) | [MIT](library/gstack-retro/LICENSE) |
| [gstack-scrape](library/gstack-scrape/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/scrape) | [MIT](library/gstack-scrape/LICENSE) |
| [gstack-setup-browser-cookies](library/gstack-setup-browser-cookies/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/setup-browser-cookies) | [MIT](library/gstack-setup-browser-cookies/LICENSE) |
| [gstack-setup-gbrain](library/gstack-setup-gbrain/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/setup-gbrain) | [MIT](library/gstack-setup-gbrain/LICENSE) |
| [gstack-skillify](library/gstack-skillify/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/skillify) | [MIT](library/gstack-skillify/LICENSE) |
| [gstack-sync-gbrain](library/gstack-sync-gbrain/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/sync-gbrain) | [MIT](library/gstack-sync-gbrain/LICENSE) |
| [gstack-unfreeze](library/gstack-unfreeze/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/unfreeze) | [MIT](library/gstack-unfreeze/LICENSE) |
| [gstack-upgrade](library/gstack-upgrade/SKILL.md) | garrytan/gstack contributors | [upstream](https://github.com/garrytan/gstack/tree/c7ae63201ab193a7dc7fb7e0d81238645111ffac/upgrade) | [MIT](library/gstack-upgrade/LICENSE) |
| [handoff](library/handoff/SKILL.md) | Matt Pocock | [upstream](https://github.com/mattpocock/skills/tree/49dd158d1076134a641b33efb035946536778336/skills/productivity/handoff) | [MIT](library/handoff/LICENSE) |
| [implement](library/implement/SKILL.md) | Matt Pocock | [upstream](https://github.com/mattpocock/skills/tree/49dd158d1076134a641b33efb035946536778336/skills/engineering/implement) | [MIT](library/implement/LICENSE) |
| [improve-codebase-architecture](library/improve-codebase-architecture/SKILL.md) | Matt Pocock | [upstream](https://github.com/mattpocock/skills/tree/49dd158d1076134a641b33efb035946536778336/skills/engineering/improve-codebase-architecture) | [MIT](library/improve-codebase-architecture/LICENSE) |
| [prototype](library/prototype/SKILL.md) | Matt Pocock | [upstream](https://github.com/mattpocock/skills/tree/49dd158d1076134a641b33efb035946536778336/skills/engineering/prototype) | [MIT](library/prototype/LICENSE) |
| [research](library/research/SKILL.md) | Matt Pocock | [upstream](https://github.com/mattpocock/skills/tree/49dd158d1076134a641b33efb035946536778336/skills/engineering/research) | [MIT](library/research/LICENSE) |
| [setup-matt-pocock-skills](library/setup-matt-pocock-skills/SKILL.md) | Matt Pocock | [upstream](https://github.com/mattpocock/skills/tree/49dd158d1076134a641b33efb035946536778336/skills/engineering/setup-matt-pocock-skills) | [MIT](library/setup-matt-pocock-skills/LICENSE) |
| [tdd](library/tdd/SKILL.md) | Matt Pocock | [upstream](https://github.com/mattpocock/skills/tree/49dd158d1076134a641b33efb035946536778336/skills/engineering/tdd) | [MIT](library/tdd/LICENSE) |
| [teach](library/teach/SKILL.md) | Matt Pocock | [upstream](https://github.com/mattpocock/skills/tree/49dd158d1076134a641b33efb035946536778336/skills/productivity/teach) | [MIT](library/teach/LICENSE) |
| [to-questionnaire](library/to-questionnaire/SKILL.md) | Matt Pocock | [upstream](https://github.com/mattpocock/skills/tree/49dd158d1076134a641b33efb035946536778336/skills/productivity/to-questionnaire) | [MIT](library/to-questionnaire/LICENSE) |
| [to-spec](library/to-spec/SKILL.md) | Matt Pocock | [upstream](https://github.com/mattpocock/skills/tree/49dd158d1076134a641b33efb035946536778336/skills/engineering/to-spec) | [MIT](library/to-spec/LICENSE) |
| [to-tickets](library/to-tickets/SKILL.md) | Matt Pocock | [upstream](https://github.com/mattpocock/skills/tree/49dd158d1076134a641b33efb035946536778336/skills/engineering/to-tickets) | [MIT](library/to-tickets/LICENSE) |
| [triage](library/triage/SKILL.md) | Matt Pocock | [upstream](https://github.com/mattpocock/skills/tree/49dd158d1076134a641b33efb035946536778336/skills/engineering/triage) | [MIT](library/triage/LICENSE) |
| [wait-what](library/wait-what/SKILL.md) | Matt Pocock | [upstream](https://github.com/mattpocock/skills/tree/49dd158d1076134a641b33efb035946536778336/skills/productivity/wait-what) | [MIT](library/wait-what/LICENSE) |
| [wayfinder](library/wayfinder/SKILL.md) | Matt Pocock | [upstream](https://github.com/mattpocock/skills/tree/49dd158d1076134a641b33efb035946536778336/skills/engineering/wayfinder) | [MIT](library/wayfinder/LICENSE) |
| [wizard](library/wizard/SKILL.md) | Matt Pocock | [upstream](https://github.com/mattpocock/skills/tree/49dd158d1076134a641b33efb035946536778336/skills/engineering/wizard) | [MIT](library/wizard/LICENSE) |
| [writing-for-agents](library/writing-for-agents/SKILL.md) | Matt Pocock | [upstream](https://github.com/mattpocock/skills/tree/49dd158d1076134a641b33efb035946536778336/skills/productivity/writing-for-agents) | [MIT](library/writing-for-agents/LICENSE) |

## Dependencies and deduplication

All available source files under each eligible installed directory were copied, including its references and scripts. Local Markdown file references resolve. Runtime paths, shell commands, executable references and network services need separate execution validation; link closure is not driver proof. Original library instructions retain their host/OS assumptions and do not override this repository's authorization or fixed-effort policy.

The gstack browse runtime depends on an external executable/server and browser setup. Installed compiled files under `browse/dist/` and executable/library bytecode files were excluded; this source snapshot alone cannot run those drivers. Provision any required runtime from its original project as a separately reviewed setup step. No runtime, community package or dependency was installed for this publication. The retained browser/design installation was left intact.

The older nested gstack upgrade entry was deduplicated in favor of the separately bundled `gstack-upgrade` directory. Four previously installed adapted entries were not copied again; their maintained source is in `adapters/codex/skills`. The newly added fifth entry is also maintained there. The nine retired gstack engineering directories remain in the external reversible backup and were not republished as active alternatives.

Each directory's `PROVENANCE.json` identifies the upstream reference and the installed-snapshot caveat. The reference revision establishes attribution; it does not assert every locally adapted file equals that upstream commit. Files under `agents/` remain source metadata in the library, separate from the agent-agnostic core.

## Excluded installed directories

| Directory | Reason |
|---|---|
| `.system` | host-managed platform content |
| `animation-vocabulary` | source/license ownership not established; retained locally only |
| `codex-primary-runtime` | host-managed platform content |
| `correct` | already represented by tracked core/adapter source; no duplicate installed copy |
| `creating-codebase-mem` | source/license ownership not established; retained locally only |
| `delegate-coding-pilot` | source/license ownership not established; retained locally only |
| `deslop` | source/license ownership not established; retained locally only |
| `engineering-gate` | source/license ownership not established; retained locally only |
| `evaluation-harness` | source/license ownership not established; retained locally only |
| `finalize-change` | source/license ownership not established; retained locally only |
| `literature-review` | source/license ownership not established; retained locally only |
| `literature-search-arxiv` | source/license ownership not established; retained locally only |
| `literature-search-openalex` | source/license ownership not established; retained locally only |
| `logging-best-practices` | source/license ownership not established; retained locally only |
| `no-ai-slop` | source/license ownership not established; retained locally only |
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

One confidential local skill is excluded without its identity, paths, contents or assets. Plugin caches were not inspected or copied; their redistribution terms require separate review. No credentials, auth files, private session/history storage or unrelated personal data were inspected for publication.

For `logging-best-practices`, metadata names an author and MIT, but a complete redistributable license/source record for the installed copy was not established. The other ownership-uncertain entries likewise remain local. These exclusions are incomplete coverage, not permission grants. Establish provenance before adding them.
