$ErrorActionPreference = "Stop"

$vaultRoot = "C:\Users\<YOUR_WINDOWS_USER>\Documents\Obsidian\YourVault\Second Brain (pc)"
$scriptsDir = Join-Path $vaultRoot ".claude\scripts"

$importScript = Join-Path $scriptsDir "import_claude_export.py"
$organizeScript = Join-Path $scriptsDir "organize_claude_chats.py"
$normalizeScript = Join-Path $scriptsDir "normalize_ai_sessions.py"
$defaultExport = Join-Path $HOME "Downloads\conversations.json"

Write-Host "== Daily AI maintenance ==" -ForegroundColor Cyan

if (Test-Path $defaultExport) {
    Write-Host "[1/3] Importing Claude export from Downloads..." -ForegroundColor Yellow
    python $importScript --input $defaultExport
} else {
    Write-Host "[1/3] Skipping Claude import (no Downloads\conversations.json)." -ForegroundColor DarkYellow
}

Write-Host "[2/3] Organizing Claude chats..." -ForegroundColor Yellow
python $organizeScript

Write-Host "[3/3] Normalizing AI session metadata..." -ForegroundColor Yellow
python $normalizeScript

Write-Host "Daily AI maintenance complete." -ForegroundColor Green
