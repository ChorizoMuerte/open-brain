# setup-claude-skills.ps1 — Second Brain V2
# Idempotent — safe to run every time. Creates ~/.claude/skills junction pointing to vault skills.

$vaultSkills = "H:\My Drive\Personal\2. P Areas\Second Brain V2\.claude\skills"
$claudeSkills = "$HOME\.claude\skills"

if (-not (Test-Path "$HOME\.claude")) {
    New-Item -ItemType Directory -Path "$HOME\.claude" | Out-Null
}

if (-not (Test-Path $claudeSkills)) {
    if (Test-Path $vaultSkills) {
        New-Item -ItemType Junction -Path $claudeSkills -Target $vaultSkills | Out-Null
        Write-Host "[Claude Skills] Junction created: $claudeSkills -> $vaultSkills" -ForegroundColor Green
    } else {
        Write-Host "[Claude Skills] Vault skills folder not found: $vaultSkills" -ForegroundColor Yellow
    }
} else {
    Write-Host "[Claude Skills] Already linked — nothing to do." -ForegroundColor Cyan
}
