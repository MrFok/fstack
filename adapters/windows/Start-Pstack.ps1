[CmdletBinding()]
param(
    [ValidateSet('small','medium','large')][string]$Tier,
    [string]$CodexHome,
    [string]$ProjectDirectory = (Get-Location).Path,
    [switch]$PrintCommand,
    [switch]$Help
)
$ErrorActionPreference = 'Stop'
if ($Help) {
    Write-Output 'Start-Pstack.ps1 [-Tier small|medium|large] [-ProjectDirectory path] [-PrintCommand]. Starts a new interactive CLI with an effort-only profile; does not select a model or change security.'
    return
}
. (Join-Path $PSScriptRoot 'Common.ps1')
$targetHome = Get-PstackCodexHome $CodexHome
if (-not $Tier) {
    $selectionPath = Join-Path $targetHome 'pstack.local.json'
    if (-not (Test-Path -LiteralPath $selectionPath)) { throw 'Run setup-pstack and choose a tier first.' }
    $selection = Get-Content -LiteralPath $selectionPath -Raw | ConvertFrom-Json
    if ($selection.schemaVersion -ne 1 -or $selection.tier -notin @('small','medium','large')) { throw 'Invalid local tier selection.' }
    $Tier = $selection.tier
    if ($selection.effort -ne (Get-PstackEffort $Tier)) { throw 'Tier and effort disagree; rerun setup-pstack.' }
}
$Tier = $Tier.ToLowerInvariant()
$effort = Get-PstackEffort $Tier
$profile = Join-Path $targetHome "pstack-$Tier.config.toml"
if (-not (Test-Path -LiteralPath $profile) -or [IO.File]::ReadAllText($profile) -ne "model_reasoning_effort = `"$effort`"`n") {
    throw 'Missing or conflicting profile; run setup-pstack.'
}
$project = (Resolve-Path -LiteralPath $ProjectDirectory).Path
$arguments = @('--profile', "pstack-$Tier", '-c', "model_reasoning_effort=`"$effort`"", '--cd', $project)
if ($PrintCommand) {
    [pscustomobject]@{executable='codex'; arguments=$arguments; codexHome=$targetHome; effort=$effort; launchesModel=$false}
    return
}
$savedHome = $env:CODEX_HOME
try {
    $env:CODEX_HOME = $targetHome
    & codex @arguments
    if ($LASTEXITCODE -ne 0) { throw "Codex exited with code $LASTEXITCODE" }
} finally { $env:CODEX_HOME = $savedHome }
