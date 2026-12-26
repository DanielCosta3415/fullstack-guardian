@echo off
setlocal EnableExtensions DisableDelayedExpansion
set "GUARDIAN_SCRIPT=%~dp0Validate-WindowsCodex.ps1"
set "GUARDIAN_BROWSER=0"
if not "%~2"=="" goto usage
if /i "%~1"=="-Browser" set "GUARDIAN_BROWSER=1"
if not "%~1"=="" if "%GUARDIAN_BROWSER%"=="0" goto usage
rem Resolve the host before starting the script. Never relax an execution policy.
"%SystemRoot%\System32\WindowsPowerShell\v1.0\powershell.exe" -NoProfile -NonInteractive -Command ^
  "$ErrorActionPreference='Stop'; $exe=Join-Path $env:ProgramFiles 'PowerShell\7\pwsh.exe';" ^
  "if (!(Test-Path -LiteralPath $exe -PathType Leaf)) { $exe=(Get-Command pwsh.exe -CommandType Application -ErrorAction SilentlyContinue | Select-Object -First 1).Source };" ^
  "if (!$exe) { $base=(Get-Content -LiteralPath (Join-Path $HOME '.cache\codex-runtimes\codex-primary-runtime\selected-framework') -Raw).Trim(); $apps=Join-Path $env:ProgramFiles 'WindowsApps';" ^
  "if ([IO.Path]::GetDirectoryName($base) -ne $apps -or [IO.Path]::GetFileName($base) -notmatch '^openai\.codexprimaryruntime\.[a-z0-9._-]+__3k8sg7r9htsxt$') { throw 'Unrecognized Codex runtime' }; $exe=Join-Path $base 'dependencies\native\powershell\pwsh.exe' };" ^
  "$opts=if ($env:GUARDIAN_BROWSER -eq '1') { ,@('-Browser') } else { '-IncludePacks','-GlobalExisting' }; & $exe -NoProfile -NonInteractive -File $env:GUARDIAN_SCRIPT @opts; exit $LASTEXITCODE"
exit /b %errorlevel%
:usage
echo Usage: Guardian.cmd [-Browser] 1>&2
exit /b 64
