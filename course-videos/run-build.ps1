# Runs a lesson build unattended: keeps the computer awake while it runs and writes everything to
# <out>\build.log, ending with a "wrapper: build exited with code N" line. See README.md.
#
#   powershell -ExecutionPolicy Bypass -File run-build.ps1 -Lessons playwright-m02,playwright-m03
#   powershell -ExecutionPolicy Bypass -File run-build.ps1 -Lessons --all,--skip-built -Out D:\videos\lessons
#
# The keep-awake request belongs to this process and ends with it; no power settings are changed.
param(
    [string]$Python = 'python',
    [string]$Out = (Join-Path $PSScriptRoot 'out'),
    [string[]]$Lessons
)

Add-Type -Namespace Win32 -Name Power -MemberDefinition '[DllImport("kernel32.dll")] public static extern uint SetThreadExecutionState(uint esFlags);'
$ES_CONTINUOUS = [uint32]2147483648      # 0x80000000
$ES_SYSTEM_REQUIRED = [uint32]1
[void][Win32.Power]::SetThreadExecutionState($ES_CONTINUOUS -bor $ES_SYSTEM_REQUIRED)

$Lessons = @($Lessons | ForEach-Object { $_ -split ',' } | Where-Object { $_ })
if (-not $Lessons) { throw 'Pass -Lessons: lesson ids, or build.py options such as --all' }
New-Item -ItemType Directory -Force -Path $Out | Out-Null
$log = Join-Path $Out 'build.log'

# The command line goes to cmd.exe through environment variables, so paths with spaces or quotes survive.
$env:PYTHONIOENCODING = 'utf-8'
$env:PYTHONUNBUFFERED = '1'
$env:BUILD_PY = $Python
$env:BUILD_OUT = $Out
$env:BUILD_LOG = $log
$env:BUILD_LESSONS = $Lessons -join ' '
Push-Location $PSScriptRoot
try {
    cmd.exe --% /s /c ""%BUILD_PY%" build.py %BUILD_LESSONS% --out "%BUILD_OUT%" > "%BUILD_LOG%" 2>&1"
    Add-Content -Path $log -Value "wrapper: build exited with code $LASTEXITCODE at $(Get-Date -Format s)" -Encoding UTF8
} finally {
    Pop-Location
    [void][Win32.Power]::SetThreadExecutionState($ES_CONTINUOUS)
}
