# Credits and sources

## Included in this repository

Lauren Tan's original [pstack](https://github.com/cursor/plugins/tree/99743e9c151c8537cbbf1f98bb38f34ef3368453/pstack) informed the shared principles, playbooks, correction workflow, and four entry points. It is [MIT licensed](../LICENSE). The original revision, file hashes, and adaptation notes are in [provenance](../docs/provenance.md) and [upstream.lock.json](../upstream.lock.json).

| Included skill or workflow | Original source | Author | License |
|---|---|---|---|
| `setup-pstack` | [Setup](https://github.com/cursor/plugins/blob/99743e9c151c8537cbbf1f98bb38f34ef3368453/pstack/skills/setup-pstack/SKILL.md) | Lauren Tan | MIT |
| `poteto-mode`, principles, investigation, bug fix, feature, refactoring | [Mode and playbooks](https://github.com/cursor/plugins/tree/99743e9c151c8537cbbf1f98bb38f34ef3368453/pstack/skills/poteto-mode) | Lauren Tan | MIT |
| Review workflow | [Interrogate](https://github.com/cursor/plugins/tree/99743e9c151c8537cbbf1f98bb38f34ef3368453/pstack/skills/interrogate) | Lauren Tan | MIT |
| `poteto-help` | [Help](https://github.com/cursor/plugins/blob/99743e9c151c8537cbbf1f98bb38f34ef3368453/pstack/skills/poteto-help/SKILL.md) | Lauren Tan | MIT |
| `correct` | [Correct](https://github.com/cursor/plugins/blob/99743e9c151c8537cbbf1f98bb38f34ef3368453/pstack/skills/correct/SKILL.md) | Lauren Tan | MIT |

Local workflow choices and integration changes are maintained for Ricky Fok's harness. Original notices remain with the installed entry files.

## Referenced local skills

These libraries remain outside this repository. Installed copies may include local changes; the links identify the upstream project, not a claim that the installed copy matches its current release.

| Skill | Upstream author and source | License |
|---|---|---|
| `domain-modeling` | Matt Pocock, [source](https://github.com/mattpocock/skills/tree/main/skills/engineering/domain-modeling) | [MIT](https://github.com/mattpocock/skills/blob/main/LICENSE) |
| `codebase-design` | Matt Pocock, [source](https://github.com/mattpocock/skills/tree/main/skills/engineering/codebase-design) | MIT |
| `tdd` | Matt Pocock, [source](https://github.com/mattpocock/skills/tree/main/skills/engineering/tdd) | MIT |
| `diagnosing-bugs` | Matt Pocock, [source](https://github.com/mattpocock/skills/tree/main/skills/engineering/diagnosing-bugs) | MIT |
| `code-review` | Matt Pocock, [source](https://github.com/mattpocock/skills/tree/main/skills/engineering/code-review) | MIT |
| `research` | Matt Pocock, [source](https://github.com/mattpocock/skills/tree/main/skills/engineering/research) | MIT |
| `writing-for-agents` | Matt Pocock, [source](https://github.com/mattpocock/skills/tree/main/skills/productivity/writing-for-agents) | MIT |
| `browse`, `qa`, `qa-only` | [garrytan/gstack](https://github.com/garrytan/gstack) contributors | [MIT](https://github.com/garrytan/gstack/blob/main/LICENSE) |
| `engineering-gate`, `finalize-change`, `oracle-testing`, `deslop`, `no-ai-slop` | Retained local installations; original author/source not recorded in their metadata | Not established for the local copies; not redistributed |

The local engineering standards reference cites [Google Engineering Practices](https://google.github.io/eng-practices/). That reference does not establish authorship or licensing of the local skill itself.

For the five unrecorded skills, inspection covered their frontmatter, UI metadata, supporting references, source/package manifests, notices, license files, relevant Git checkout markers, and the global installer source lock. No author/source/license record or Git checkout was found, and the installer lock has no entries for them. Private chat and session history were not used to infer authorship.

Unrecorded provenance is a limitation, not an implied license grant. Verify it before redistributing a retained local skill. No additional local skill source or assets are bundled by this inventory.
