param([string]$FixtureRoot = [IO.Path]::GetTempPath())
$ErrorActionPreference = 'Stop'
$repository = Split-Path -Parent $PSScriptRoot
. (Join-Path $repository 'adapters/windows/Common.ps1')
$fixture = Join-Path $FixtureRoot ('fok-harness-closure-' + [guid]::NewGuid().ToString('N'))
$targetHome = Join-Path $fixture 'Codex home'
$skillRoot = Join-Path $targetHome 'skills'
$backupRoot = Join-Path $fixture 'external-backups'
$owners = Get-Content -LiteralPath (Join-Path $repository 'adapters/codex/owners.json') -Raw | ConvertFrom-Json
foreach ($owner in $owners.PSObject.Properties) {
    $path = Join-Path $skillRoot $owner.Value
    New-Item -ItemType Directory -Path (Split-Path -Parent $path) -Force | Out-Null
    [IO.File]::WriteAllText($path, "---`nname: fixture`ndescription: fixture`n---`nFixture owner.`n")
}
$retired = (Get-Content -LiteralPath (Join-Path $repository 'adapters/windows/retirement-plan.json') -Raw | ConvertFrom-Json).directories
foreach ($name in $retired) {
    $path = Join-Path $skillRoot $name
    New-Item -ItemType Directory -Path $path -Force | Out-Null
    [IO.File]::WriteAllText((Join-Path $path 'SKILL.md'), "original $name")
}
[IO.File]::WriteAllText((Join-Path $skillRoot 'gstack-review/required.md'), 'Required retained-owner reference.')
[IO.File]::AppendAllText((Join-Path $skillRoot 'tdd/SKILL.md'), "`n[Required reference](../gstack-review/required.md)`n")
$baseline = Get-PstackTreeHash $targetHome
$rejected = $false
try {
    $null = & (Join-Path $repository 'adapters/windows/Install-Pstack.ps1') -LegacyMigration -CodexHome $targetHome -BackupRoot $backupRoot -Apply 2>&1
} catch { $rejected = $_.Exception.Message -like '*Retained owner validation failed*' }
$unchanged = (Get-PstackTreeHash $targetHome) -eq $baseline
$noBackup = -not (Test-Path -LiteralPath $backupRoot)
Write-Output "Fixture retained: $fixture"
if (-not ($rejected -and $unchanged -and $noBackup)) {
    throw "Retirement closure regression failed: rejected=$rejected; originalTreeUnchanged=$unchanged; noBackupCreated=$noBackup"
}
Write-Output 'PASS: required reference into a retirement target is rejected before any installation or backup mutation.'
