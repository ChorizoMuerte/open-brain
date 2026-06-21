# Weekly YouTube processor — runs via Task Scheduler every Sunday at 8pm
# Logs output to .claude/logs/youtube_weekly.log

$vault = (Resolve-Path (Join-Path $PSScriptRoot '..\..')).Path
$script = "$vault\.claude\scripts\youtube_processor.py"
$logDir = "$vault\.claude\logs"
$logFile = "$logDir\youtube_weekly.log"

if (-not (Test-Path $logDir)) {
    New-Item -ItemType Directory -Path $logDir | Out-Null
}

$timestamp = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
Add-Content -Path $logFile -Value "`n=== $timestamp ==="

python $script --days 7 2>&1 | Tee-Object -FilePath $logFile -Append
