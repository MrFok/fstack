# Validation record

## Portable setup

In a clean project on Windows, Codex CLI 0.179.0 returned enabled project paths for fstack and oracle-testing through skills/list. This checked discovery without a model call. The portable fixtures check all inventory guides, owner paths, Markdown links, independent oracle packaging, deterministic ZIP output, conflict handling, updates, failed writes and rollback. See [tests](../tests/portable_test.py). These checks do not establish behavioral quality or live Cursor, remote, browser or cross-platform support.

## Historical Windows runs

Validated with the installed Codex CLI 0.162.1 on Windows and PowerShell 7. Source is pinned to the original pstack v0.15.25 commit in the lockfile.

- Assembled package: exactly five entry skills, five internal playbooks, explicit-only Codex policy metadata, exact upstream license in each installed entry, and no dangling local Markdown links.
- Shared core: static check rejects Codex/Cursor invocation, tool, and path assumptions.
- Retained owner closure: 18 directly linked local reference files resolve across eight designated owners. File availability is not runtime driver proof.
- Original provenance: all 39 locked source files match their downloaded SHA-256 hashes.
- Windows fixtures: 20 assertions pass, covering help/preview without writes, scoped installation/retirement, repeat-install refusal without mutation, exact rollback, repeat rollback, later-edit conflict protection, all three tier mappings, idempotent selection, spaced paths, explicit effort arguments, invalid-tier rejection, profile conflicts, base model/provider/security preservation, and unrelated-project isolation.
- Review regressions: hidden files added or modified after installation block rollback and survive unchanged; required owner links into a retirement directory are rejected before any installation or backup mutation. All three cases reproduced the original defects in isolated Windows fixtures before the fixes and pass afterward. Tree hashes include hidden files, and retained-reference safety checks also apply when Python optimizations are enabled.
- Installed CLI configuration: a synthetic home passes each named profile through the supported runtime prompt-input parser. Malformed profile TOML is rejected, proving that parser reads the named file. Separately, app-server `config/read` confirms the explicit CLI override gives medium/high/xhigh while preserving the synthetic existing model and approval/sandbox settings. `app-server` does not itself accept `--profile`, so the probe uses these distinct checks.
- PowerShell scripts parse; the bundled Codex skill validator accepts all five assembled entrypoints.
- Live local installation: five entry directories installed, nine allowlisted gstack directories backed up externally, and 96 other skill entry files verified unchanged. All 54 inventoried original gstack entry hashes match in their active or backed-up locations. Rollback preview reports no conflicts.

Initial installation and fixture validation used no model turns. No tier was chosen during installation; tier selection is a separate local step. Default model/provider/security configuration was not edited.

## Fresh CLI smoke

One later user-approved model turn checked help and a read-only investigation of a two-line fixture. Fresh discovery found all four entries enabled, and ephemeral-thread metadata reported high effort. The help explained medium-to-high mapping; the workflow read the real fixture and returned its two literal lines and count. Protected configuration, installed skill files, fixture files, and tracked source matched their before-run fingerprints.

PowerShell reads failed in that session; a Node file-read fallback succeeded. This establishes the small read-only flow, not general shell or browser-driver support. No child-agent run, paid evaluation matrix, broad benchmark, real-app/browser journey, merge, or deployment was performed. Child effort remains unverified. CLI profile use does not establish desktop activation or change an existing chat.

Local tier state, model/provider identity, usage details, and raw runtime artifacts are not part of the shared source. Existing custom roles, models, credentials, permissions, security configuration, browser/design files, and unrelated settings were preserved.

Fixtures, diagnostic outputs, machine bindings, and transaction manifests stay local and outside version control. Re-run the deterministic checks after source or adapter changes; this record does not turn unperformed real-world checks into passes.

## Overview and documentation checks

Local links in the README, requirements, credits, complete skill-source index and supporting documentation resolve. The README workflow diagram was removed at the user's request. Earlier Markdown checks did not establish client-side Mermaid rendering; that check is no longer relevant to the current README.

Desktop skill-picker visibility remains unverified. The documented desktop route and the user check needed to confirm it are in [installation](installation.md).

## Source library and Comment Sicko integration

The source library validator checks 73 directories, all 250 published source hashes, 219 license/permission/notice/provenance files, 23 recorded non-confidential exclusions, deduplication and local Markdown closure. Compiled browser runtimes, host-managed content, plugin caches, private content and ownership-uncertain skills are excluded. This is source coverage, not portable runtime proof.

Six isolated local Git tests cover exact changed-file scope, traversal/unchanged/vendor/generated/non-code rejection, staged plus unstaged diff pinning, untracked code inclusion, legal text retention, review/change authority metadata, and zero file mutation. Static policy checks cover the strict deletion baseline, five keep categories, safety-suppression flags, one rejected-report retry and behavioral proof. These tests do not measure LLM judgment or prove a fresh independent reviewer ran. The shared policy and no-comments wrapper are linked from the three code-change playbooks and the mode adapter. No additional model turns, benchmarks or paid evaluation matrix were run.

The earlier fresh CLI smoke covered the original four entries only; no-comments was added afterward and receives static/fixture coverage. Desktop discovery of all five remains unverified.

The reference-only pstack catalog lists 54 pinned definitions with descriptions, status and source fingerprints. Each downloaded definition matched the pinned tree's Git blob before catalog generation. Static validation checks catalog count, source URLs, fingerprints, distinct coverage statuses, five adapted entries and the no-install boundary. The catalog does not register skills or change the installation. Adopted pins, catalog references and future last-checked upstream heads are distinguished in the update process; no scheduler was created.

A sequential Comment Sicko policy pass on newly authored Python helpers/tests removed five redundant module docstrings; no protected comments or code behavior were changed, and there were no MUST KILL findings. No independent reviewer or child run is claimed. The source snapshot preserves two upstream trailing-whitespace lines in gstack-plan-tune/SKILL.md; owned files pass the whitespace check separately. The original publication scan checked working-tree content for 524 indexed filenames; it did not establish exact staged-blob coverage. This limitation was corrected and the published commit was rescanned as recorded below.

## Exact publication-snapshot regression

An isolated harmless marker staged in Git but removed from the working copy passed the original scanner, reproducing its index/worktree mismatch. The corrected scanner reads index object IDs and raw Git blobs, or an explicitly resolved committed tree with --revision. It does not use checkout filters or follow working-tree paths. Eight isolated Git fixtures pass for staged-versus-working differences in both directions, staged deletion, rename, symlink mode, gitlink mode, unmerged entries and committed-tree scanning with a missing working file. Symlinks, gitlinks and unmerged entries fail closed for separate review.

The corrected scanner checked all 524 files in published commit 379f22238c758f86dd65cd7e3b74d93e7be99bb4, tree 14bd872097c521cdf7228effe615d0fda2d29944, with no prohibited-content findings. This is no evidence of a leak in that commit; the earlier scan method was insufficient. The scanner reports the exact snapshot identity and checks bounded patterns plus local-only markers, not every possible secret format.

The comment-scope helper is explicitly working-tree-only against HEAD and rejects clean committed files. The adapter now directs committed/base-branch reviews to read-only Git diff/file tools with exact resolved base and target commits. Review-only still authorizes no edits.

## Resolved source-library additions

Added the actual installed engineering-gate, finalize-change, no-ai-slop and deslop source snapshots without changing their active installations. The two custom skills use explicit private-repository permission records, with no personal author attribution, invented external source or public license. The two upstream-derived adaptations preserve Peter Yang and Cursor MIT notices and pinned original source/license fingerprints. The installed no-ai-slop instruction and eval changes, and the more extensive deslop rewrite, are documented rather than overwritten to manufacture an exact upstream match.

Nine additional source files and twelve attribution/permission files bring the library to 73 directories and 250 source files. All four additions passed the private-marker and personal-path checks without needing replacements; packaging caches were excluded. Seventeen uncertain provenance cases remain excluded. No extra entry points were installed and no models, providers, credentials, permissions or security configuration were changed by these source-only additions.
