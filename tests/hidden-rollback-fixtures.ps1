param([string]$FixtureRoot = [IO.Path]::GetTempPath())
$ErrorActionPreference = 'Stop'
$repository = Split-Path -Parent $PSScriptRoot
. (Join-Path $repository 'adapters/windows/Common.ps1')
$restore = Join-Path $repository 'adapters/windows/Restore-Pstack.ps1'
$fixture = Join-Path $FixtureRoot ('fok-harness-hidden-' + [guid]::NewGuid().ToString('N'))
$failures = @()
foreach ($scenario in @('added','modified')) {
    $targetHome = Join-Path $fixture $scenario
    $skillRoot = Join-Path $targetHome 'skills'
    $skill = Join-Path $skillRoot 'poteto-help'
    $transaction = Join-Path $targetHome 'backup'
    $manifestPath = Join-Path $transaction 'manifest.json'
    $hidden = Join-Path $skill 'hidden-user-file.txt'
    New-Item -ItemType Directory -Path $skill,$transaction -Force | Out-Null
    [IO.File]::WriteAllText((Join-Path $skill 'SKILL.md'), 'original skill')
    if ($scenario -eq 'modified') {
        [IO.File]::WriteAllText($hidden, 'original hidden content')
        [IO.File]::SetAttributes($hidden, [IO.FileAttributes]::Hidden)
    }
    $manifest = [ordered]@{
        schemaVersion=1; codexHome=$targetHome; skillRoot=$skillRoot
        statePath=(Join-Path $targetHome 'pstack-install.local.json')
        retired=@(); installed=@([ordered]@{name='poteto-help'; hash=(Get-PstackTreeHash $skill)})
        status='installed'
    }
    $manifest | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath $manifestPath -Encoding UTF8
    $manifestHash = (Get-FileHash -LiteralPath $manifestPath -Algorithm SHA256).Hash
    if (Test-Path -LiteralPath $hidden) { [IO.File]::SetAttributes($hidden, [IO.FileAttributes]::Normal) }
    [IO.File]::WriteAllText($hidden, "later hidden $scenario content")
    [IO.File]::SetAttributes($hidden, [IO.FileAttributes]::Hidden)
    if (-not ([IO.File]::GetAttributes($hidden) -band [IO.FileAttributes]::Hidden)) { throw 'Fixture must have the Windows Hidden attribute.' }
    $rejected = $false
    try { $null = & $restore -Manifest $manifestPath -Apply } catch { $rejected = $_.Exception.Message -like '*Rollback conflict*' }
    $survives = (Test-Path -LiteralPath $hidden) -and [IO.File]::ReadAllText($hidden) -eq "later hidden $scenario content"
    $untouched = (Get-FileHash -LiteralPath $manifestPath -Algorithm SHA256).Hash -eq $manifestHash
    if ($rejected -and $survives -and $untouched) {
        Write-Output "PASS: hidden file $scenario after installation blocks rollback and survives unchanged."
    } else {
        $failures += $scenario
        Write-Output "FAIL: hidden file $scenario; conflict=$rejected; survives=$survives; manifestUnchanged=$untouched"
    }
}
Write-Output "Isolated fixtures retained: $fixture"
if ($failures.Count) { throw "Hidden rollback regression failed: $($failures -join ', ')" }
