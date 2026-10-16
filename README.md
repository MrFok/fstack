# fok-harness

A small, agent-agnostic engineering workflow core adapted from [Lauren Tan's original pstack](https://github.com/cursor/plugins/tree/99743e9c151c8537cbbf1f98bb38f34ef3368453/pstack), version 0.15.25. Original MIT license and attribution are preserved. This is a reviewed subset, not the full upstream plugin.

Read [core/principles.md](core/principles.md) directly with any agent. It links the shared proof contract. The five [playbooks](core/playbooks/feature.md) cover investigation, bug fixes, features, refactoring, and review; [correction](core/correction.md) prevents demonstrated recurring mistakes. These files have no agent commands, model choices, operating-system paths, or assumed tools.

`adapters/codex/` owns Codex skill registration, retained-owner bindings, and runtime guidance. `adapters/windows/` owns Windows packaging, scoped installation, tier helpers, and rollback. Only Codex + Windows is implemented and tested. Cursor and Mac adapters are deferred; no integration support is claimed for them.

## Codex on Windows

Use PowerShell 7. The existing Codex CLI must support separate named profile files (0.134.0+; validated locally with 0.162.1). No model, package, provider, authentication, or permission setup is included.

First validate the source and assemble a package in a new ignored local directory:

```powershell
& ./adapters/windows/Build-Package.ps1 -OutputDirectory ./local/package-review
python ./scripts/validate.py ./local/package-review --owner-root "$env:USERPROFILE/.codex/skills"
& ./tests/windows-fixtures.ps1
& ./tests/hidden-rollback-fixtures.ps1
& ./tests/retirement-closure-fixtures.ps1
python ./tests/config-probe.py
```

Python is used only for static/fixture checks, with its standard library. The fixture script accepts `-FixtureRoot` when a sandbox redirects its temporary directory outside permitted roots. It leaves synthetic fixtures for inspection; paths are printed locally. The config probe reads a synthetic CLI configuration through app-server stdio and sends no model requests.

Preview the exact install/retirement plan, then apply it within the user's authorization:

```powershell
& ./adapters/windows/Install-Pstack.ps1
& ./adapters/windows/Install-Pstack.ps1 -Apply
```

The installer requires the retained owners in [owners.json](adapters/codex/owners.json), installs four explicit-only entry skills, and moves only the nine directories in [retirement-plan.json](adapters/windows/retirement-plan.json) to an external backup. It never edits `config.toml`, existing model/provider configuration, authentication, or security settings. It retains browser/design runtime and all other skills. Installation prints the rollback manifest path. Re-running a completed install is a safe refusal; a reviewed update uses rollback then reinstallation.

The four entries are `$setup-pstack`, `$poteto-mode`, `$poteto-help`, and `$correct`. Help explains without starting work. Setup asks which tier to select:

| Tier | Reasoning effort |
|---|---|
| small | medium |
| medium | high |
| large | xhigh |

Setup writes only adapter-owned `pstack-<tier>.config.toml` files and a local selection. It does not select a model or launch a run. The installed `setup-pstack/scripts/Start-Pstack.ps1` starts a new interactive CLI on request, using the selected profile plus an explicit effort override. A tier label is not runtime proof. Desktop settings and running chats are not changed. Native/custom child configurations can override inherited effort; work stays in-process unless the host can verify an authorized child uses the intended effort and current model.

## Reversal and updates

Preview and apply a rollback with the printed manifest:

```powershell
& ./adapters/windows/Restore-Pstack.ps1 -Manifest '<local manifest path>'
& ./adapters/windows/Restore-Pstack.ps1 -Manifest '<local manifest path>' -Apply
```

Rollback restores manifest-listed skills and refuses later edits or changed backups. It preserves later tier choices and profiles; those are not created by installation. To undo a later setup, remove only its four generated files after confirming the three profile files still contain exactly their documented effort lines and the selection is still the adapter's schema. Do not remove a conflicting or subsequently customized file.

See [provenance](docs/provenance.md), [compatibility and limitations](docs/compatibility.md), and [reviewed updates](docs/updates.md). No automatic update scheduler, unattended installation, paid evaluation matrix, publishing, PR opening, or merge automation is installed. Machine bindings, backups, runtime evidence, secrets, and histories stay local and ignored.
