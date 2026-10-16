[CmdletBinding()]
param([Parameter(Mandatory)][string]$OutputDirectory)
$ErrorActionPreference = 'Stop'
. (Join-Path $PSScriptRoot 'Common.ps1')
$repository = [IO.Path]::GetFullPath((Join-Path $PSScriptRoot '../..'))
$output = [IO.Path]::GetFullPath($OutputDirectory)
if (Test-Path -LiteralPath $output) { throw "Build destination already exists: $output" }
New-Item -ItemType Directory -Path $output -Force | Out-Null
$names = @(Get-Content -LiteralPath (Join-Path $repository 'adapters/codex/entrypoints.json') -Raw | ConvertFrom-Json)
foreach ($name in $names) {
    Copy-Item -LiteralPath (Join-Path $repository "adapters/codex/skills/$name") -Destination (Join-Path $output $name) -Recurse
}
Copy-Item -LiteralPath (Join-Path $repository 'core') -Destination (Join-Path $output 'poteto-mode/core') -Recurse
$scripts = Join-Path $output 'setup-pstack/scripts'
New-Item -ItemType Directory -Path $scripts -Force | Out-Null
foreach ($name in @('Common.ps1','Select-Tier.ps1','Start-Pstack.ps1')) {
    Copy-Item -LiteralPath (Join-Path $PSScriptRoot $name) -Destination (Join-Path $scripts $name)
}
$output
