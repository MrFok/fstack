[CmdletBinding()]
param(
    [string]$CodexHome,
    [string]$BackupRoot,
    [switch]$Apply,
    [switch]$LegacyMigration,
    [switch]$Help
)
$ErrorActionPreference = 'Stop'
if ($Help) {
    Write-Output 'Install-Pstack.ps1 [-CodexHome path] [-BackupRoot path] [-Apply]. Use -LegacyMigration only to retire old skills in the historical Windows layout. Defaults to portable installation. Without Apply, validates and reports the exact scoped plan. No model runs or default config edits.'
    return
}
. (Join-Path $PSScriptRoot 'Common.ps1')
if (-not $IsWindows) { throw 'Only the Windows adapter is implemented.' }
$repository = [IO.Path]::GetFullPath((Join-Path $PSScriptRoot '../..'))
$targetHome = Get-PstackCodexHome $CodexHome
$skillRoot = Join-Path $targetHome 'skills'
$names = @(Get-Content -LiteralPath (Join-Path $repository 'adapters/codex/entrypoints.json') -Raw | ConvertFrom-Json)
$retired = (Get-Content -LiteralPath (Join-Path $PSScriptRoot 'retirement-plan.json') -Raw | ConvertFrom-Json).directories
$owners = Get-Content -LiteralPath (Join-Path $repository 'adapters/codex/owners.json') -Raw | ConvertFrom-Json
if (-not $LegacyMigration) {
    if ($BackupRoot) { throw 'BackupRoot is only for explicit legacy migration. Portable backups are adjacent to the skills directory.' }
    Write-Verbose 'Using the full portable installation. Existing skills and configuration are preserved.'
    $arguments = @('install', '--root', $skillRoot)
    if ($Apply) { $arguments += '--apply' }
    & python -B (Join-Path $repository 'scripts/fstack.py') @arguments
    if ($LASTEXITCODE -ne 0) { throw 'Portable installation failed.' }
    return
}
$bindings = [ordered]@{schemaVersion=1; owners=[ordered]@{}}
foreach ($owner in $owners.PSObject.Properties) {
    $path = Assert-PstackChildPath $skillRoot (Join-Path $skillRoot $owner.Value)
    if (-not (Test-Path -LiteralPath $path -PathType Leaf)) { throw "Required retained owner is missing: $($owner.Name) at $path" }
    $bindings.owners[$owner.Name] = $path
}
$statePath = Join-Path $targetHome 'pstack-install.local.json'
if (Test-Path -LiteralPath $statePath) {
    $state = Get-Content -LiteralPath $statePath -Raw | ConvertFrom-Json
    if ($state.schemaVersion -ne 1) { throw 'Existing installation state is not recognized.' }
    foreach ($entry in $state.installed) {
        $path = Assert-PstackChildPath $skillRoot (Join-Path $skillRoot $entry.name)
        if (-not (Test-Path -LiteralPath $path) -or (Get-PstackTreeHash $path) -ne $entry.hash) { throw "Installed skill changed; preserve and review before update: $($entry.name)" }
    }
    throw 'This adapter is already installed. For a reviewed source update, restore its manifest first, then install the reviewed version. No files changed.'
}
foreach ($name in $names) {
    $path = Assert-PstackChildPath $skillRoot (Join-Path $skillRoot $name)
    if (Test-Path -LiteralPath $path) { throw "Existing skill conflict; no files changed: $path" }
}
foreach ($name in $retired) {
    if ($name -notmatch '^gstack-[a-z-]+$') { throw 'Invalid retirement allowlist.' }
    $null = Assert-PstackChildPath $skillRoot (Join-Path $skillRoot $name)
}
$ownerValidation = & python (Join-Path $repository 'scripts/validate.py') --owners-only --owner-root $skillRoot
if ($LASTEXITCODE -ne 0) { throw 'Retained owner validation failed before any filesystem changes.' }
if (-not $Apply) {
    [pscustomobject]@{install=$names; retire=@($retired | Where-Object { Test-Path -LiteralPath (Join-Path $skillRoot $_) }); preserveAllOtherSkills=$true; defaultConfigModified=$false; tierSelected=$false}
    return
}
if (-not $BackupRoot) { $BackupRoot = Join-Path $env:LOCALAPPDATA 'FokHarness/backups' }
$backupBase = [IO.Path]::GetFullPath($BackupRoot)
foreach ($forbidden in @($skillRoot,$repository)) {
    $prefix = [IO.Path]::GetFullPath($forbidden).TrimEnd('\','/')
    if ($backupBase.Equals($prefix,[StringComparison]::OrdinalIgnoreCase) -or $backupBase.StartsWith($prefix+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)) {
        throw 'Backups must be outside active skill discovery and the shared repository.'
    }
}
$transaction = Join-Path $backupBase ((Get-Date -Format 'yyyyMMdd-HHmmss') + '-' + [guid]::NewGuid().ToString('N').Substring(0,8))
$stage = Join-Path $transaction 'package'
New-Item -ItemType Directory -Path $transaction -Force | Out-Null
$null = & (Join-Path $PSScriptRoot 'Build-Package.ps1') -OutputDirectory $stage
$bindings | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath (Join-Path $stage 'fstack/bindings.local.json') -Encoding UTF8
$validation = & python (Join-Path $repository 'scripts/validate.py') $stage --owner-root $skillRoot
if ($LASTEXITCODE -ne 0) { throw 'Package or retained-owner reference validation failed before skill changes.' }
$manifestPath = Join-Path $transaction 'manifest.json'
$manifest = [ordered]@{schemaVersion=1; codexHome=$targetHome; skillRoot=$skillRoot; statePath=$statePath; retired=@(); installed=@(); status='prepared'}
$preserved = @(Get-ChildItem -LiteralPath $skillRoot -Recurse -Filter 'SKILL.md' -File | Where-Object {
    $relative=$_.FullName.Substring($skillRoot.Length+1)
    ($relative -split '[\\/]')[0] -notin $retired
} | ForEach-Object { [pscustomobject]@{path=$_.FullName; hash=(Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash} })
$preserved | ConvertTo-Json -Depth 3 | Set-Content -LiteralPath (Join-Path $transaction 'preserved-skills.json') -Encoding UTF8
try {
    $manifest | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath $manifestPath -Encoding UTF8
    foreach ($name in $retired) {
        $source = Assert-PstackChildPath $skillRoot (Join-Path $skillRoot $name)
        if (-not (Test-Path -LiteralPath $source)) { continue }
        if ((Get-Item -LiteralPath $source).LinkType) { throw "Retirement target is a link: $source" }
        $destination = Assert-PstackChildPath $transaction (Join-Path $transaction "retired/$name")
        New-Item -ItemType Directory -Path (Split-Path -Parent $destination) -Force | Out-Null
        $entry = [pscustomobject]@{name=$name; backup=$destination; hash=(Get-PstackTreeHash $source)}
        $manifest.retired += $entry
        $manifest | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath $manifestPath -Encoding UTF8
        Move-Item -LiteralPath $source -Destination $destination
    }
    foreach ($name in $names) {
        $source = Assert-PstackChildPath $stage (Join-Path $stage $name)
        $destination = Assert-PstackChildPath $skillRoot (Join-Path $skillRoot $name)
        $manifest.installed += [pscustomobject]@{name=$name; hash=(Get-PstackTreeHash $source)}
        $manifest | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath $manifestPath -Encoding UTF8
        Move-Item -LiteralPath $source -Destination $destination
    }
    foreach ($entry in $preserved) {
        if ((Get-FileHash -LiteralPath $entry.path -Algorithm SHA256).Hash -ne $entry.hash) { throw "Preserved skill changed: $($entry.path)" }
    }
    $manifest.status = 'installed'
    $manifest | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath $manifestPath -Encoding UTF8
    [ordered]@{schemaVersion=1; manifest=$manifestPath; installed=$manifest.installed} | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath $statePath -Encoding UTF8
    [pscustomobject]@{status='installed'; manifest=$manifestPath; installed=$names; retired=@($manifest.retired.name); preservedSkillEntries=$preserved.Count; tierSelected=$false}
} catch {
    Write-Warning "Installation did not complete. Restore from $manifestPath after inspecting any conflicts."
    throw
}
