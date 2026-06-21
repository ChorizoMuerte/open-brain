# One-time public scrub for Second Brain (pc). Copy, customize patterns, then run:
#   powershell -ExecutionPolicy Bypass -File "Second Brain (pc)/.claude/scripts/_public_scrub_once.ps1"
# Add your own -replace lines for emails, phone numbers, hostnames, and API keys — do not commit real values here.
$ErrorActionPreference = 'Stop'
$root = (Resolve-Path (Join-Path $PSScriptRoot '..\..')).Path
if (-not (Test-Path (Join-Path $root 'AGENTS.md'))) {
  Write-Error "AGENTS.md not found under: $root"
}
$ext = @('*.md', '*.json', '*.ps1', '*.py', '*.bat', '*.yml', '*.yaml')
Get-ChildItem -Path $root -Recurse -Include $ext -File | ForEach-Object {
  if ($_.FullName -match '[\\/]\.git[\\/]') { return }
  $c = [System.IO.File]::ReadAllText($_.FullName)
  $orig = $c
  $c = $c -replace '100\.90\.101\.25', '<TAILSCALE_IP_HOME>'
  $c = $c -replace '100\.114\.234\.114', '<TAILSCALE_IP_WORK>'
  $c = $c -replace '100\.70\.218\.84', '<TAILSCALE_IP_EDGE>'
  $c = $c -replace '100\.126\.99\.55', '<TAILSCALE_IP_MAC>'
  $c = $c -replace '100\.92\.86\.28', '<TAILSCALE_IP_PHONE>'
  $c = $c -replace 'sk-proj-[A-Za-z0-9_-]+', '<REDACTED_OPENAI_KEY>'
  $c = $c -replace 'sk-[A-Za-z0-9]{20,}', '<REDACTED_API_KEY>'
  $c = $c -replace 'C:\\Users\\[A-Za-z0-9._-]+', 'C:\Users\<YOUR_WINDOWS_USER>'
  $c = $c -replace 'C:/Users/[A-Za-z0-9._-]+', 'C:/Users/<YOUR_WINDOWS_USER>'
  $c = $c -replace '/Users/[A-Za-z0-9._-]+', '/Users/<YOUR_MAC_USER>'
  if ($c -ne $orig) {
    [System.IO.File]::WriteAllText($_.FullName, $c)
    Write-Host "Updated: $($_.FullName.Substring($root.Length))"
  }
}
