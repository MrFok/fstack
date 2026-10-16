[CmdletBinding()]
param(
    [ValidateSet('small','medium','large')][string]$Tier,
    [string]$CodexHome,
    [switch]$Help
)
$ErrorActionPreference = 'Stop'
if ($Help) {
    Write-Output 'Select-Tier.ps1 [-Tier small|medium|large] [-CodexHome path]. Small=medium, medium=high, large=xhigh. No model is launched.'
    return
}
. (Join-Path $PSScriptRoot 'Common.ps1')
if (-not $Tier) { $Tier = Read-Host 'Choose small (medium), medium (high), or large (xhigh)' }
if ($Tier -notin @('small','medium','large')) { throw 'Choose exactly small, medium, or large.' }
$Tier = $Tier.ToLowerInvariant()
$targetHome = Get-PstackCodexHome $CodexHome
$selectionPath = Join-Path $targetHome 'pstack.local.json'
$selection = [ordered]@{schemaVersion=1; tier=$Tier; effort=(Get-PstackEffort $Tier)}
if (Test-Path -LiteralPath $selectionPath) {
    $old = Get-Content -LiteralPath $selectionPath -Raw | ConvertFrom-Json
    if ($old.schemaVersion -ne 1 -or $old.tier -notin @('small','medium','large') -or $old.effort -ne (Get-PstackEffort $old.tier)) {
        throw 'Existing selection is not an adapter-owned valid tier selection.'
    }
}
$profiles = foreach ($name in @('small','medium','large')) {
    $profilePath = Join-Path $targetHome "pstack-$name.config.toml"
    $content = "model_reasoning_effort = `"$(Get-PstackEffort $name)`"`n"
    if ((Test-Path -LiteralPath $profilePath) -and [IO.File]::ReadAllText($profilePath) -ne $content) {
        throw "Profile conflict; preserve and review the existing file: $profilePath"
    }
    [pscustomobject]@{path=$profilePath; content=$content}
}
New-Item -ItemType Directory -Path $targetHome -Force | Out-Null
foreach ($profile in $profiles) {
    if (-not (Test-Path -LiteralPath $profile.path)) { [IO.File]::WriteAllText($profile.path, $profile.content) }
}
$json = ($selection | ConvertTo-Json) + "`n"
if (-not (Test-Path -LiteralPath $selectionPath) -or [IO.File]::ReadAllText($selectionPath) -ne $json) {
    [IO.File]::WriteAllText($selectionPath, $json)
}
[pscustomobject]@{tier=$Tier; effort=$selection.effort; selection=$selectionPath; profiles=@($profiles.path); runtimeActivated=$false}
