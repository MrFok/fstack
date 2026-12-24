# Installation and validation

## One full installation

Use Python 3.10+ with its standard library. From a trusted checkout run the following commands. The first prints a preview. The second applies the same plan. For an offline release replace `scripts/fstack.py` with the path to `fstack.zip` in every command. Run the ZIP directly without unpacking.

```sh
python scripts/fstack.py install
python scripts/fstack.py install --apply
python scripts/fstack.py doctor
```

The default destination is `~/.agents/skills`, shared by [Codex](https://developers.openai.com/codex/skills/) and [Cursor](https://cursor.com/docs/context/skills). For one project append `--root /path/to/project/.agents/skills` to every command. Install outside the harness checkout when testing discovery. Review user and project skills first. A competing user-level host installation blocks first-time global installation. Prefer a disposable project to test alongside it. Do not keep duplicate active installations with ambiguous precedence.

The installer manages `fstack` and a standalone `oracle-testing`. Existing standalone oracles stay untouched. The portable oracle guide is always reachable inside fstack. All inventory names and aliases resolve through `fstack/catalog.md`. Try “Use fstack with tdd” or “Use fstack with browse”. Guides load on demand. The private-permission snapshots stay out of the release. See [sources](../skills/CREDITS.md). No scripts from third-party guides run at install time. Browser binaries, developer tools, authentication and external services require separate verification.

For automatic routing, merge [the short rule](../adapters/codex/routing.md) once into applicable instructions. Preserve existing project guidance. Refresh the host and check both entries and their paths. Ask for a named guide and check that it actually opens. Test the real tool separately. Doctor compares every managed file to the release and detects edits. It cannot prove host activation or tool availability.

### Upgrade and recovery

Preview and apply `install` again from a new trusted release. `rollback` restores the preceding installation, or removes a first install. `uninstall` removes managed entries from discovery. Both preview unless you add `--apply`. Keep the same root. State and backup directories live beside the target at `.fstack-<skills directory name>`. Keep them out of version control and cloud images. Preserve local edits before upgrading. Unexpected files, links, changed backups or another installation in progress block replacement. If interrupted, inspect the state, backup and live directories before attempting recovery.

### Cursor and experimental remote use

Use the same portable installer locally. For an already approved remote workspace, run it against the remote project's `.agents/skills` directory during setup, then run doctor and check discovery there. Confirm the project's build and test commands work on that machine. Do not copy personal credentials, local state or machine paths. No hosted worker, sync, secrets, network changes or paid runs are configured. See [environment setup](https://cursor.com/docs/cloud-agent/setup). Cursor and remote execution still need live testing.

### Build an offline release

```sh
python -B -m unittest discover -s tests -p "*_test.py"
python scripts/fstack.py bundle --output fstack.zip
```

Use a new output path. Distribute the reviewed archive with its separately verified SHA-256. The included manifest checks consistency only. Run code only from trusted sources.

## Historical Windows migration

Only use this section for a deliberate migration of the old personal Codex layout. The Windows wrapper defaults to the portable installer under the chosen Codex home. The optional legacy switch retains the original retirement and effort tooling.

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

The legacy path uses Python for static and fixture checks. The fixture script accepts `-FixtureRoot` when a sandbox redirects its temporary directory outside permitted roots. It leaves synthetic fixtures for inspection; paths are printed locally. The config probe reads a synthetic CLI configuration through app-server stdio and sends no model requests.

Preview the exact install/retirement plan, then apply it within the user's authorization:

```powershell
& ./adapters/windows/Install-Pstack.ps1 -LegacyMigration
& ./adapters/windows/Install-Pstack.ps1 -LegacyMigration -Apply
```

Only the legacy migration requires the retained owners in [owners.json](../adapters/codex/owners.json) and moves only the nine directories in [retirement-plan.json](../adapters/windows/retirement-plan.json) to an external backup. It preserves model/provider configuration, authentication, permissions, and other skills. Installation prints the rollback manifest path. A reviewed update uses rollback followed by reinstallation.

Use `$fstack` to request the workflow directly. To route by risk before existing specialist skills, add the [short routing rule](../adapters/codex/routing.md) to the applicable `AGENTS.md`. The installer leaves working agreements under the user's control. `$poteto-mode` is an explicit compatibility alias. `$poteto-help`, `$correct`, `$no-comments`, and `$setup-pstack` are explicit helpers. Choose optional effort settings through `$setup-pstack` when you want a separate CLI profile.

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

Invoke `$poteto-help` for an explanation or `$fstack` with the task and an observable completion criterion. To select the same effort for a direct CLI invocation, use `codex --profile pstack-medium -c 'model_reasoning_effort="high"' --cd 'C:/path/to/project'`. This selects effort for the new CLI session.

## Desktop use

Open Skills and look for `fstack`. Use `@` in the ChatGPT desktop composer, or `/skills` or `$` in Codex CLI/IDE. Confirm that a fresh chat discovers the intended entry. [Official skill documentation](https://learn.chatgpt.com/docs/build-skills)

Keep the existing desktop model. If its effort control offers High, select High to match this harness's medium tier. Available controls depend on the client and model; see the [official subagent and reasoning guidance](https://learn.chatgpt.com/docs/agent-configuration/subagents). The CLI profile and setup helper do not switch desktop effort or prove the value used by an existing conversation.

The picker confirms discovery. To verify routing, check an actual turn for a read of the installed entry and the matching playbook. A localized edit should complete with its ordinary focused check.

## Reversal and updates

Preview and apply a rollback with the printed manifest:

```powershell
& ./adapters/windows/Restore-Pstack.ps1 -Manifest '<local manifest path>'
& ./adapters/windows/Restore-Pstack.ps1 -Manifest '<local manifest path>' -Apply
```

Rollback restores manifest-listed skills and refuses later edits or changed backups. It preserves later tier choices and profiles; those are not created by installation. To undo a later setup, remove only its four generated files after confirming the three profile files still contain exactly their documented effort lines and the selection is still the adapter's schema. Do not remove a conflicting or subsequently customized file.

See [provenance](provenance.md), [compatibility and limitations](compatibility.md), and [reviewed updates](updates.md). No automatic update scheduler, unattended installation, paid evaluation matrix, publishing, PR opening, or merge automation is installed. Machine bindings, backups, runtime evidence, secrets, and histories stay local and ignored.
