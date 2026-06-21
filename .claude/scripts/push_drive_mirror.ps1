$ErrorActionPreference = "Stop"
$vaultRoot = "C:\Users\<YOUR_WINDOWS_USER>\Documents\Obsidian\YourVault\Second Brain (pc)"
$py = Join-Path $vaultRoot ".claude\scripts\push_drive_mirror.py"

if (-not $args.Count) {
    Write-Host "Usage: .\push_drive_mirror.ps1 <path-to-note.md> [--dry-run]" -ForegroundColor Yellow
    exit 1
}

python $py @args
