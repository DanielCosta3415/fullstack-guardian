# Return an existing Python >= 3.11; no downloads, PATH or policy changes.
function Find-GuardianPython {
    param([switch]$PathOnly)
    # The desktop runtime ships Python alongside native/powershell.
    $bundled = [IO.Path]::GetFullPath((Join-Path $PSHOME '..\..\python\python.exe'))
    $guardianCandidates = @(
        @{ Command = 'py'; Prefix = @('-3') },
        @{ Command = 'python'; Prefix = @() },
        @{ Command = 'python3'; Prefix = @() }
    )
    if (-not $PathOnly -and (Split-Path (Split-Path $PSHOME) -Leaf) -eq 'native' -and (Test-Path -LiteralPath $bundled -PathType Leaf)) {
        $guardianCandidates += @{ Command = $bundled; Prefix = @() }
    }
    foreach ($guardianCandidate in $guardianCandidates) {
        $guardianExecutable = Get-Command $guardianCandidate.Command -CommandType Application -ErrorAction SilentlyContinue | Select-Object -First 1
        if (-not $guardianExecutable) { continue }
        if ($guardianExecutable.Source -like '*\Microsoft\WindowsApps\python*.exe') { continue }
        $guardianPrefix = $guardianCandidate.Prefix
        $guardianProbeResult = 1
        try {
            $guardianPriorPreference = $ErrorActionPreference
            $ErrorActionPreference = 'Continue'
            & $guardianExecutable.Source @guardianPrefix -c 'import sys;sys.exit(0 if sys.version_info >= (3,11) else 1)' 2>$null
            $guardianProbeResult = $LASTEXITCODE
        } catch { $guardianProbeResult = 1 }
        finally { $ErrorActionPreference = $guardianPriorPreference }
        if ($guardianProbeResult -eq 0) {
            return @{ Executable = $guardianExecutable.Source; Prefix = $guardianPrefix }
        }
    }
    throw 'Python 3.11+ not found. No installation, PATH change or privilege elevation was attempted.'
}
