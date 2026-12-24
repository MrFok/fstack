# Credits and sources

## Included in this repository

Lauren Tan's original [pstack](https://github.com/cursor/plugins/tree/99743e9c151c8537cbbf1f98bb38f34ef3368453/pstack) informed the shared principles, playbooks, correction workflow, and the original entry points. It is [MIT licensed](../LICENSE). The original revision, file hashes, and adaptation notes are in [provenance](../docs/provenance.md) and [upstream.lock.json](../upstream.lock.json).

| Included skill or workflow | Original source | Author | License |
|---|---|---|---|
| `setup-pstack` | [Setup](https://github.com/cursor/plugins/blob/99743e9c151c8537cbbf1f98bb38f34ef3368453/pstack/skills/setup-pstack/SKILL.md) | Lauren Tan | MIT |
| `poteto-mode`, principles, investigation, bug fix, feature, refactoring | [Mode and playbooks](https://github.com/cursor/plugins/tree/99743e9c151c8537cbbf1f98bb38f34ef3368453/pstack/skills/poteto-mode) | Lauren Tan | MIT |
| Review workflow | [Interrogate](https://github.com/cursor/plugins/tree/99743e9c151c8537cbbf1f98bb38f34ef3368453/pstack/skills/interrogate) | Lauren Tan | MIT |
| `poteto-help` | [Help](https://github.com/cursor/plugins/blob/99743e9c151c8537cbbf1f98bb38f34ef3368453/pstack/skills/poteto-help/SKILL.md) | Lauren Tan | MIT |
| `no-comments`, Comment Sicko | [Original skill and agent](../docs/pstack-comparison.md#comment-sicko-adaptation) | Lauren Tan | MIT |
| `correct` | [Correct](https://github.com/cursor/plugins/blob/99743e9c151c8537cbbf1f98bb38f34ef3368453/pstack/skills/correct/SKILL.md) | Lauren Tan | MIT |

Local workflow choices and integration changes are maintained for Ricky Fok's harness. Original notices remain with the installed entry files.

## Portable release

The [portable guides](portable/) for engineering preparation, final acceptance and specification-based oracle testing are new fstack workflows. They implement these responsibilities without importing the private-permission snapshots or the unattributed personal oracle skill. The original rows below document the historical library. The release retains license, attribution and provenance files for third-party guides and adjusts relative links to their packaged filenames.

## Bundled and retained skills

The [source library](LIBRARY.md) contains 73 installed skill directories and their supporting source files. Upstream-derived copies carry LICENSE, NOTICE.md and PROVENANCE.json. The two local custom copies carry PERMISSION.md instead of an invented public license. [inventory.json](inventory.json) records source and published hashes. Upstream links identify the original project; installed adaptations are not claimed identical to upstream.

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
| `no-ai-slop` | Peter Yang, [pinned original](https://github.com/petergyang/no-ai-slop/tree/000650b156983f5159695b441477f4e63b25dc85/skills/no-ai-slop); local instruction and eval adaptations retained | [MIT original](library/no-ai-slop/LICENSE) |
| `deslop` | Cursor, [pinned Team Kit original](https://github.com/cursor/plugins/tree/99743e9c151c8537cbbf1f98bb38f34ef3368453/cursor-team-kit/skills/deslop); substantially rewritten local adaptation retained | [MIT original](library/deslop/LICENSE) |
| `engineering-gate`, `finalize-change` | Local custom skills; no author attribution or external provenance asserted | User-authorized private-repository copies; see each PERMISSION.md |
| `oracle-testing` | Retained local installation; original author/source not established | Not established; not redistributed |

The local engineering standards reference cites [Google Engineering Practices](https://google.github.io/eng-practices/). That reference does not establish authorship or licensing of the local skill itself.

For `oracle-testing`, inspection covered frontmatter, UI metadata, references, manifests, notices, licenses, relevant Git checkout markers and the global installer source lock. Its author/source/license remains unrecorded. Private chat and session history were not used to infer authorship.

The root MIT license preserves the pstack source license; it does not relicense the local custom copies or replace per-directory terms. No personal author attribution is asserted for those two skills. Their permission is limited to inclusion in this existing private repository, not wider public redistribution.

Unresolved provenance remains a limitation rather than an implied license grant. Host-managed content, plugin caches, confidential content, compiled runtime artifacts and the remaining uncertain entries stay excluded. See the complete [inclusion/exclusion record](LIBRARY.md).
