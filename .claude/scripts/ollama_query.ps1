# ollama_query.ps1 — Send a prompt to a local Ollama instance and print the response.
#
# Usage:
#   powershell -File ollama_query.ps1 -Model qwen3:latest -Prompt "Your prompt here"
#
# Or from bash:
#   powershell -NonInteractive -File ".claude/scripts/ollama_query.ps1" -Model "qwen3:latest" -Prompt "Your prompt"

param(
    [string]$Model = "qwen3:latest",
    [string]$Prompt
)

if (-not $Prompt) {
    Write-Error "Usage: ollama_query.ps1 -Model <model> -Prompt <prompt>"
    exit 1
}

$OllamaUrl = "http://localhost:11434/api/chat"

$Body = @{
    model    = $Model
    messages = @(@{ role = "user"; content = $Prompt })
    stream   = $false
} | ConvertTo-Json -Depth 5

try {
    $Response = Invoke-RestMethod -Uri $OllamaUrl -Method Post -Body $Body -ContentType "application/json" -TimeoutSec 120
    Write-Output $Response.message.content
}
catch {
    Write-Error "[Ollama not reachable] $_`nMake sure Ollama is running: ollama serve"
    exit 1
}
