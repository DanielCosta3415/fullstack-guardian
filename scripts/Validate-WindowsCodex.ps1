# Opt-in Windows-native Codex acceptance smoke. No elevated permissions or downloads.
# Example dry-run: powershell -File scripts/Validate-WindowsCodex.ps1
# Example quota-consuming: powershell -File scripts/Validate-WindowsCodex.ps1 -RunNative -Out C:\Temp\guardian-native-new

param(
    [switch]$Browser,
    [switch]$RunNative,
    [string]$Out,
    [switch]$IncludePacks,
    [switch]$AutomaticReview,
    [switch]$GlobalExisting
)
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
 . (Join-Path $PSScriptRoot 'Find-GuardianPython.ps1')
$guardianPython = Find-GuardianPython
$pythonExecutable = $guardianPython.Executable
$arguments = $guardianPython.Prefix
Push-Location $root
try {
    if ($Browser) {
        if ($RunNative) { throw 'Choose either -Browser or -RunNative.' }
        $report = Join-Path ([IO.Path]::GetTempPath()) ('guardian-browser-' + [guid]::NewGuid().ToString('N'))
        & $pythonExecutable @arguments tools/guardian_browser_checks.py --run --out $report
        if ($LASTEXITCODE -ne 0) { throw "Browser verification failed. See $report" }
        Write-Output "Report $report\report.json"
        return
    }
    & $pythonExecutable @arguments tools/guardian_registry.py validate
    if ($LASTEXITCODE -ne 0) { throw 'Registry validation failed' }
    & $pythonExecutable @arguments tools/guardian_platform.py security-lint
    if ($LASTEXITCODE -ne 0) { throw 'Configuration security lint failed' }
    $guardianPreviewArguments = @('--all')
    if ($IncludePacks) { $guardianPreviewArguments += '--include-packs' }
    if ($GlobalExisting) {
        if (-not $IncludePacks) { throw '-GlobalExisting requires -IncludePacks.' }
        $guardianPreviewArguments += '--global-existing'
    }
    & $pythonExecutable @arguments tools/test_native_agents.py @guardianPreviewArguments
    if ($LASTEXITCODE -ne 0) { throw 'Native test preview failed' }
    if (-not $RunNative) {
        Write-Output 'DRY-RUN ONLY. No Codex model, quota, permissions or files changed.'
        return
    }
    if ([string]::IsNullOrWhiteSpace($Out)) {
        throw 'Specify a NEW output directory via -Out for native tests.'
    }
    $codex = Get-Command 'codex' -ErrorAction SilentlyContinue
    if (-not $codex) { throw 'Authenticated Codex CLI is required.' }
    $outputPath = [System.IO.Path]::GetFullPath($Out)
    if ((Test-Path -LiteralPath $outputPath) -and ((Get-ChildItem -LiteralPath $outputPath -Force | Measure-Object).Count -gt 0)) {
        throw 'Output path must be new or empty.'
    }
    Write-Output 'The following explicitly authorized command consumes Codex account quota:'
    $guardianNativeArguments = $guardianPreviewArguments + @('--run', '--out', $outputPath)
    if ($AutomaticReview) { $guardianNativeArguments += @('--approvals-reviewer','auto-review') }
    Write-Output ('python tools/test_native_agents.py ' + ($guardianNativeArguments -join ' '))
    & $pythonExecutable @arguments tools/test_native_agents.py @guardianNativeArguments
    if ($LASTEXITCODE -ne 0) { throw 'Native validation failed or some agent types were not verified.' }
    Write-Output 'Native smoke completed. Independently inspect result files before claiming operational readiness.'
}
catch {
    Write-Error $_
    exit 2
}
finally {
    Pop-Location
}
