[CmdletBinding()]
param([string]$OutputDirectory)
$ErrorActionPreference = 'Stop'
$repository = Split-Path -Parent $PSScriptRoot
$lock = Get-Content -LiteralPath (Join-Path $repository 'upstream.lock.json') -Raw | ConvertFrom-Json
if (-not $OutputDirectory) { $OutputDirectory = Join-Path $repository 'local/upstream-verified' }
$output = [IO.Path]::GetFullPath($OutputDirectory)
if ($lock.repository -ne 'https://github.com/cursor/plugins' -or $lock.revision -notmatch '^[a-f0-9]{40}$') { throw 'Invalid approved upstream lock.' }
foreach ($entry in $lock.files) {
    if ($entry.path -notmatch '^pstack/[a-zA-Z0-9._/-]+$' -or $entry.path.Split('/') -contains '..') { throw 'Unsafe upstream path.' }
    $target = [IO.Path]::GetFullPath((Join-Path $output $entry.path))
    if (-not $target.StartsWith($output.TrimEnd('\','/')+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)) { throw 'Download escapes output directory.' }
    New-Item -ItemType Directory -Path (Split-Path -Parent $target) -Force | Out-Null
    Invoke-WebRequest -Uri "https://raw.githubusercontent.com/cursor/plugins/$($lock.revision)/$($entry.path)" -OutFile $target
    if ((Get-FileHash -LiteralPath $target -Algorithm SHA256).Hash.ToLowerInvariant() -ne $entry.sha256) { throw "Source hash mismatch: $($entry.path)" }
}
Write-Output "Verified $($lock.files.Count) original files at $($lock.revision). No downloaded code executed."
