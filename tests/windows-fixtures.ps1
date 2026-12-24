param([string]$FixtureRoot = [IO.Path]::GetTempPath())
$ErrorActionPreference = 'Stop'
$repository = Split-Path -Parent $PSScriptRoot
. (Join-Path $repository 'adapters/windows/Common.ps1')
$fixture = Join-Path $FixtureRoot ('fok-harness-fixture-' + [guid]::NewGuid().ToString('N'))
$targetHome = Join-Path $fixture 'Codex home with spaces'
$skillRoot = Join-Path $targetHome 'skills'
$backupRoot = Join-Path $fixture 'external-backups'
$unrelated = Join-Path $fixture 'unrelated project'
New-Item -ItemType Directory -Path $skillRoot,$unrelated -Force | Out-Null
$owners = Get-Content -LiteralPath (Join-Path $repository 'adapters/codex/owners.json') -Raw | ConvertFrom-Json
foreach ($owner in $owners.PSObject.Properties) {
    $path = Join-Path $skillRoot $owner.Value
    New-Item -ItemType Directory -Path (Split-Path -Parent $path) -Force | Out-Null
    [IO.File]::WriteAllText($path, "---`nname: fixture`ndescription: fixture`n---`nSafe local retained owner.`n")
}
$retired = (Get-Content -LiteralPath (Join-Path $repository 'adapters/windows/retirement-plan.json') -Raw | ConvertFrom-Json).directories
foreach ($name in $retired) {
    $path = Join-Path $skillRoot $name
    New-Item -ItemType Directory -Path $path -Force | Out-Null
    [IO.File]::WriteAllText((Join-Path $path 'SKILL.md'), "original $name")
}
[IO.File]::WriteAllText((Join-Path $targetHome 'config.toml'), "model = `"fixture-existing-model`"`nmodel_provider = `"fixture-provider`"`napproval_policy = `"on-request`"`nsandbox_mode = `"workspace-write`"`n")
[IO.File]::WriteAllText((Join-Path $unrelated 'keep.txt'), 'unrelated fixture')
$baseline = Get-PstackTreeHash $targetHome
$unrelatedHash = Get-PstackTreeHash $unrelated
$installer = Join-Path $repository 'adapters/windows/Install-Pstack.ps1'
$restore = Join-Path $repository 'adapters/windows/Restore-Pstack.ps1'
$selector = Join-Path $repository 'adapters/windows/Select-Tier.ps1'
$launcher = Join-Path $repository 'adapters/windows/Start-Pstack.ps1'
$checks = [Collections.Generic.List[string]]::new()
function Check([bool]$Condition,[string]$Name) { if(-not $Condition){throw "FAIL: $Name"}; $checks.Add($Name) }
$null = & $selector -Help
$null = & $launcher -Help
$null = & $installer -Help
Check ((Get-PstackTreeHash $targetHome) -eq $baseline) 'help writes nothing'
$null = & $installer -LegacyMigration -CodexHome $targetHome -BackupRoot $backupRoot
Check ((Get-PstackTreeHash $targetHome) -eq $baseline) 'preview writes nothing'
$install = & $installer -LegacyMigration -CodexHome $targetHome -BackupRoot $backupRoot -Apply
Check ($install.installed.Count -eq 6 -and $install.installed -contains 'fstack' -and $install.retired.Count -eq 9) 'scoped install includes fstack and retires only the allowlist'
Check ((Get-Content -LiteralPath (Join-Path $skillRoot 'poteto-mode/SKILL.md') -Raw).Contains('../fstack/SKILL.md')) 'legacy entry resolves to fstack'
$bindings = Get-Content -LiteralPath (Join-Path $skillRoot 'fstack/bindings.local.json') -Raw | ConvertFrom-Json
Check ($bindings.owners.design -eq (Join-Path $skillRoot 'codebase-design/SKILL.md')) 'fstack resolves the installed design specialist'
$postInstall = Get-PstackTreeHash $targetHome
$rejected=$false
try { $null = & $installer -LegacyMigration -CodexHome $targetHome -BackupRoot $backupRoot -Apply } catch { $rejected=$_.Exception.Message -like '*already installed*' }
Check ($rejected -and (Get-PstackTreeHash $targetHome) -eq $postInstall) 'repeat install preserves state'
$null = & $restore -Manifest $install.manifest -Apply
Check ((Get-PstackTreeHash $targetHome) -eq $baseline) 'rollback restores exact original tree'
$null = & $restore -Manifest $install.manifest -Apply
Check ((Get-PstackTreeHash $targetHome) -eq $baseline) 'repeat rollback is idempotent'
$install = & $installer -LegacyMigration -CodexHome $targetHome -BackupRoot $backupRoot -Apply
$modified=Join-Path $skillRoot 'poteto-help/SKILL.md'
$original=[IO.File]::ReadAllText($modified)
[IO.File]::AppendAllText($modified,"`nlater user edit")
$rejected=$false
try { $null=& $restore -Manifest $install.manifest -Apply } catch { $rejected=$_.Exception.Message -like '*Rollback conflict*' }
Check ($rejected -and (Test-Path -LiteralPath (Join-Path $skillRoot 'poteto-mode'))) 'rollback refuses later edits before mutations'
[IO.File]::WriteAllText($modified,$original)
$null=& $restore -Manifest $install.manifest -Apply
$configHash=(Get-FileHash -LiteralPath (Join-Path $targetHome 'config.toml')).Hash
foreach($entry in @(@('small','medium'),@('medium','high'),@('large','xhigh'))) {
    $selected=& $selector -CodexHome $targetHome -Tier $entry[0]
    Check ($selected.effort -eq $entry[1] -and -not $selected.runtimeActivated) "tier $($entry[0]) maps to $($entry[1]) without activation"
    $hash=Get-PstackTreeHash $targetHome
    $null=& $selector -CodexHome $targetHome -Tier $entry[0]
    Check ((Get-PstackTreeHash $targetHome) -eq $hash) "tier $($entry[0]) rerun idempotent"
    $command=& $launcher -CodexHome $targetHome -ProjectDirectory $unrelated -PrintCommand
    Check ($command.arguments[-1] -eq $unrelated -and $command.effort -eq $entry[1] -and $command.arguments[3] -eq "model_reasoning_effort=`"$($entry[1])`"") "Windows spaced path and effective override for $($entry[0])"
}
$beforeInvalid=Get-PstackTreeHash $targetHome
$rejected=$false
try { $null=& $selector -CodexHome $targetHome -Tier 'unlimited' } catch { $rejected=$true }
Check ($rejected -and (Get-PstackTreeHash $targetHome) -eq $beforeInvalid) 'invalid tier rejected without writes'
$profile=Join-Path $targetHome 'pstack-small.config.toml'
[IO.File]::WriteAllText($profile,'unrelated existing profile')
$rejected=$false
try { $null=& $selector -CodexHome $targetHome -Tier 'small' } catch { $rejected=$_.Exception.Message -like '*Profile conflict*' }
Check ($rejected -and [IO.File]::ReadAllText($profile) -eq 'unrelated existing profile') 'profile conflict preserved'
Check ((Get-FileHash -LiteralPath (Join-Path $targetHome 'config.toml')).Hash -eq $configHash) 'base model provider and security config unchanged'
Check ((Get-PstackTreeHash $unrelated) -eq $unrelatedHash) 'unrelated project unchanged'
$checks | ForEach-Object { Write-Output "PASS: $_" }
Write-Output "Fixture retained for inspection: $fixture"
