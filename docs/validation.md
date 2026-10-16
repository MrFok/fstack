# Validation record

Validated with the installed Codex CLI 0.162.1 on Windows and PowerShell 7. Source is pinned to the original pstack v0.15.25 commit in the lockfile.

- Assembled package: exactly four entry skills, five internal playbooks, explicit-only Codex policy metadata, exact upstream license in each installed entry, and no dangling local Markdown links.
- Shared core: static check rejects Codex/Cursor invocation, tool, and path assumptions.
- Retained owner closure: 18 directly linked local reference files resolve across eight designated owners. File availability is not runtime driver proof.
- Original provenance: all 37 locked source files match their downloaded SHA-256 hashes.
- Windows fixtures: 20 assertions pass, covering help/preview without writes, scoped installation/retirement, repeat-install refusal without mutation, exact rollback, repeat rollback, later-edit conflict protection, all three tier mappings, idempotent selection, spaced paths, explicit effort arguments, invalid-tier rejection, profile conflicts, base model/provider/security preservation, and unrelated-project isolation.
- Review regressions: hidden files added or modified after installation block rollback and survive unchanged; required owner links into a retirement directory are rejected before any installation or backup mutation. All three cases reproduced the original defects in isolated Windows fixtures before the fixes and pass afterward. Tree hashes include hidden files, and retained-reference safety checks also apply when Python optimizations are enabled.
- Installed CLI configuration: a synthetic home passes each named profile through the supported runtime prompt-input parser. Malformed profile TOML is rejected, proving that parser reads the named file. Separately, app-server `config/read` confirms the explicit CLI override gives medium/high/xhigh while preserving the synthetic existing model and approval/sandbox settings. `app-server` does not itself accept `--profile`, so the probe uses these distinct checks.
- PowerShell scripts parse; the bundled Codex skill validator accepts all four assembled entrypoints.
- Live local installation: four entry directories installed, nine allowlisted gstack directories backed up externally, and 96 other skill entry files verified unchanged. All 54 inventoried original gstack entry hashes match in their active or backed-up locations. Rollback preview reports no conflicts.

No model turns, native child-agent runs, paid evaluations, broad performance benchmarks, real-app/browser journeys, automatic merge, or deployment were performed. Child inheritance is documented, not live-tested; in-process execution remains the default. No tier was chosen during installation, and no profile or selection file was created in the real Codex home. Default user configuration was not read or edited.

The current conversation's skill catalog may be a snapshot. Installing files does not prove fresh desktop/CLI discovery or activation. Refresh/restart and explicit invocation are still required as applicable to the host. Existing custom roles, models, credentials, permissions, security configuration, browser/design files, and unrelated settings were preserved.

Fixtures, diagnostic outputs, machine bindings, and transaction manifests stay local and outside version control. Re-run the deterministic checks after source or adapter changes; this record does not turn unperformed real-world checks into passes.
