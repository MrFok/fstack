[CmdletBinding()]
param([Parameter(Mandatory)][string]$Manifest, [switch]$Apply)
$ErrorActionPreference = 'Stop'
. (Join-Path $PSScriptRoot 'Common.ps1')
$manifestPath = (Resolve-Path -LiteralPath $Manifest).Path
$transaction = Split-Path -Parent $manifestPath
$state = Get-Content -LiteralPath $manifestPath -Raw | ConvertFrom-Json
if ($state.schemaVersion -ne 1) { throw 'Unknown backup manifest.' }
$expectedRoot = Join-Path (Get-PstackCodexHome $state.codexHome) 'skills'
if ($expectedRoot -ne $state.skillRoot -or $state.statePath -ne (Join-Path $state.codexHome 'pstack-install.local.json')) { throw 'Manifest paths are inconsistent.' }
if ($state.status -eq 'restored') { Write-Output 'Already restored; no changes.'; return }
if (Test-Path -LiteralPath $state.statePath) {
    $installedState = Get-Content -LiteralPath $state.statePath -Raw | ConvertFrom-Json
    if ($installedState.manifest -ne $manifestPath) { throw 'Installation state belongs to another transaction; no files changed.' }
}
foreach ($entry in $state.installed) {
    if ($entry.name -notin @('fstack','setup-pstack','poteto-mode','poteto-help','correct','no-comments')) { throw 'Invalid installed skill name.' }
    $path = Assert-PstackChildPath $state.skillRoot (Join-Path $state.skillRoot $entry.name)
    if ((Test-Path -LiteralPath $path) -and (Get-PstackTreeHash $path) -ne $entry.hash) { throw "Rollback conflict; preserve later changes: $path" }
}
foreach ($entry in $state.retired) {
    if ($entry.name -notmatch '^gstack-[a-z-]+$') { throw 'Invalid retired skill name.' }
    $target = Assert-PstackChildPath $state.skillRoot (Join-Path $state.skillRoot $entry.name)
    $backup = Assert-PstackChildPath $transaction $entry.backup
    if (Test-Path -LiteralPath $backup) {
        if (Test-Path -LiteralPath $target) { throw "Rollback conflict; target already exists: $target" }
        if ((Get-PstackTreeHash $backup) -ne $entry.hash) { throw "Backup content changed: $backup" }
    } elseif (-not (Test-Path -LiteralPath $target) -or (Get-PstackTreeHash $target) -ne $entry.hash) { throw "Missing backup and original: $($entry.name)" }
}
if (-not $Apply) { [pscustomobject]@{remove=@($state.installed.name); restore=@($state.retired.name); conflicts=$false}; return }
foreach ($entry in $state.installed) {
    $path = Assert-PstackChildPath $state.skillRoot (Join-Path $state.skillRoot $entry.name)
    if (Test-Path -LiteralPath $path) { Remove-Item -LiteralPath $path -Recurse -Force }
}
foreach ($entry in $state.retired) {
    $backup = Assert-PstackChildPath $transaction $entry.backup
    $target = Assert-PstackChildPath $state.skillRoot (Join-Path $state.skillRoot $entry.name)
    if (Test-Path -LiteralPath $backup) { Move-Item -LiteralPath $backup -Destination $target }
}
if (Test-Path -LiteralPath $state.statePath) {
    Remove-Item -LiteralPath $state.statePath
}
$state.status = 'restored'
$state | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath $manifestPath -Encoding UTF8
Write-Output 'Restored manifest-listed skills. User config, profiles, selection, and unrelated files preserved.'
