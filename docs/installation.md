# Installation and validation

Implemented and tested integration: Codex on Windows with PowerShell 7. Other integrations are not implemented.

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
python ./scripts/validate_library.py
python ./scripts/validate_catalog.py
python ./tests/comment_scope_test.py
python ./tests/publication_scan_test.py
```

Python is used only for static/fixture checks, with its standard library. The fixture script accepts `-FixtureRoot` when a sandbox redirects its temporary directory outside permitted roots. It leaves synthetic fixtures for inspection; paths are printed locally. The config probe reads a synthetic CLI configuration through app-server stdio and sends no model requests.

Preview the exact install/retirement plan, then apply it within the user's authorization:

```powershell
& ./adapters/windows/Install-Pstack.ps1
& ./adapters/windows/Install-Pstack.ps1 -Apply
```

The installer requires the retained owners in [owners.json](../adapters/codex/owners.json), installs five explicit-only entry skills, and moves only the nine directories in [retirement-plan.json](../adapters/windows/retirement-plan.json) to an external backup. It never edits `config.toml`, existing model/provider configuration, authentication, or security settings. It retains browser/design runtime and all other skills. Installation prints the rollback manifest path. Re-running a completed install is a safe refusal; a reviewed update uses rollback then reinstallation.

The five entries are `$setup-pstack`, `$poteto-mode`, `$poteto-help`, `$correct`, and `$no-comments`. Help explains without starting work. Setup asks which tier to select:

| Tier | Reasoning effort |
|---|---|
| small | medium |
| medium | high |
| large | xhigh |

Setup writes only adapter-owned `pstack-<tier>.config.toml` files and a local selection. It does not select a model or launch a run. The installed `setup-pstack/scripts/Start-Pstack.ps1` starts a new interactive CLI on request, using the selected profile plus an explicit effort override. A tier label is not runtime proof. Desktop settings and running chats are not changed. Native/custom child configurations can override inherited effort; work stays in-process unless the host can verify an authorized child uses the intended effort and current model.

After setup, launch from the repository root with your project directory:

```powershell
& ./adapters/windows/Start-Pstack.ps1 -ProjectDirectory 'C:/path/to/project'
```

Then invoke `$poteto-help` for an explanation, or `$poteto-mode` with the task and an observable definition of done. To select the same effort for a direct CLI invocation, use `codex --profile pstack-medium -c 'model_reasoning_effort="high"' --cd 'C:/path/to/project'`. That command affects the new CLI session; it does not select a desktop setting.

## Desktop use

The current [official skill documentation](https://learn.chatgpt.com/docs/build-skills) describes a Skills sidebar and `@` skill selection in the ChatGPT desktop app. Open Skills and look for `setup-pstack`, `poteto-mode`, `poteto-help`, `correct`, and `no-comments`; then type `@` in the composer to select the needed skill. The documented CLI/IDE route is `/skills` or `$`, so do not assume the same picker syntax across surfaces.

Keep the existing desktop model. If its effort control offers High, select High to match this harness's medium tier. Available controls depend on the client and model; see the [official subagent and reasoning guidance](https://learn.chatgpt.com/docs/agent-configuration/subagents). The CLI profile and setup helper do not switch desktop effort or prove the value used by an existing conversation.

Desktop visibility has not been checked on this installation. Native UI inspection is unavailable in the current execution environment, so the user must confirm the five entries in Skills/the composer picker. This check requires no submitted prompt or model turn. If they are absent, report the missing entries before assuming desktop activation.

## Reversal and updates

Preview and apply a rollback with the printed manifest:

```powershell
& ./adapters/windows/Restore-Pstack.ps1 -Manifest '<local manifest path>'
& ./adapters/windows/Restore-Pstack.ps1 -Manifest '<local manifest path>' -Apply
```

Rollback restores manifest-listed skills and refuses later edits or changed backups. It preserves later tier choices and profiles; those are not created by installation. To undo a later setup, remove only its four generated files after confirming the three profile files still contain exactly their documented effort lines and the selection is still the adapter's schema. Do not remove a conflicting or subsequently customized file.

See [provenance](provenance.md), [compatibility and limitations](compatibility.md), and [reviewed updates](updates.md). No automatic update scheduler, unattended installation, paid evaluation matrix, publishing, PR opening, or merge automation is installed. Machine bindings, backups, runtime evidence, secrets, and histories stay local and ignored.
