# AnythingLLM + Ollama quick health check (Dwight). No secret values printed.
# Usage: powershell -ExecutionPolicy Bypass -File ".claude/scripts/anythingllm_dwight_check.ps1"

$ErrorActionPreference = 'Continue'
# Set TAILSCALE_HOME_IP locally if you probe via mesh; default loopback only in public template
$tsIp = if ($env:TAILSCALE_HOME_IP) { $env:TAILSCALE_HOME_IP } else { '127.0.0.1' }
$store = Join-Path $env:APPDATA 'anythingllm-desktop\storage'

Write-Host "=== Processes (ollama, AnythingLLM) ===" 
Get-Process -ErrorAction SilentlyContinue |
  Where-Object { $_.ProcessName -match 'ollama|AnythingLLM' } |
  Sort-Object ProcessName |
  ForEach-Object { Write-Host ("  {0} pid={1}" -f $_.ProcessName, $_.Id) }

Write-Host "`n=== Listen ports 3001 / 11434 ==="
netstat -ano | findstr ':3001 '
netstat -ano | findstr ':11434 '

Write-Host "`n=== HTTP /api/ping (expect 200) ==="
foreach ($h in @('127.0.0.1', $tsIp)) {
  try {
    $r = Invoke-WebRequest -Uri "http://${h}:3001/api/ping" -UseBasicParsing -TimeoutSec 8
    Write-Host "  http://${h}:3001/api/ping -> $($r.StatusCode) $($r.Content)"
  } catch {
    Write-Host "  http://${h}:3001/api/ping -> FAIL $($_.Exception.Message)"
  }
}

Write-Host "`n=== Ollama models (http://127.0.0.1:11434/api/tags) ==="
try {
  $t = Invoke-RestMethod -Uri 'http://127.0.0.1:11434/api/tags' -TimeoutSec 5
  $t.models | ForEach-Object { Write-Host ("  {0}" -f $_.name) }
} catch {
  Write-Host "  FAIL $($_.Exception.Message)"
}

if (Test-Path (Join-Path $store '.env')) {
  Write-Host "`n=== Non-secret .env lines ==="
  findstr /B /I "VECTOR_DB= LLM_PROVIDER= EMBEDDING_ENGINE= SERVER_PORT= " "$(Join-Path $store '.env')"
}

if (Test-Path (Join-Path $store 'documents')) {
  $n = @(Get-ChildItem (Join-Path $store 'documents') -Recurse -File -ErrorAction SilentlyContinue).Count
  Write-Host "`n=== storage/documents file count: $n ==="
}
