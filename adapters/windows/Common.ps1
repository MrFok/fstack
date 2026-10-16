Set-StrictMode -Version Latest

function Get-PstackEffort {
    param([Parameter(Mandatory)][ValidateSet('small','medium','large')][string]$Tier)
    @{ small='medium'; medium='high'; large='xhigh' }[$Tier.ToLowerInvariant()]
}

function Get-PstackCodexHome {
    param([string]$CodexHome)
    if ($CodexHome) { return [IO.Path]::GetFullPath($CodexHome) }
    if ($env:CODEX_HOME) { return [IO.Path]::GetFullPath($env:CODEX_HOME) }
    [IO.Path]::GetFullPath((Join-Path ([Environment]::GetFolderPath('UserProfile')) '.codex'))
}

function Assert-PstackChildPath {
    param([string]$Root, [string]$Path)
    $absoluteRoot = [IO.Path]::GetFullPath($Root).TrimEnd('\','/')
    $absolutePath = [IO.Path]::GetFullPath($Path)
    if (-not $absolutePath.StartsWith($absoluteRoot + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) {
        throw "Path is outside the expected root: $absolutePath"
    }
    $absolutePath
}

function Get-PstackTreeHash {
    param([string]$Path)
    $resolved = [IO.Path]::GetFullPath($Path).TrimEnd('\','/')
    $records = @(Get-ChildItem -LiteralPath $resolved -Recurse -File -Force | Sort-Object FullName | ForEach-Object {
        $relative = $_.FullName.Substring($resolved.Length + 1).Replace('\','/')
        "$relative`0$((Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash)"
    })
    $bytes = [Text.Encoding]::UTF8.GetBytes(($records -join "`n"))
    ([Convert]::ToHexString([Security.Cryptography.SHA256]::HashData($bytes))).ToLowerInvariant()
}
