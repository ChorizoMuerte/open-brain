# noknok.ps1 — Dwight personal AI router (Ollama + vault)
# Updated: 2026-04-26

$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
python -u "$scriptDir\dwight.py" @args
