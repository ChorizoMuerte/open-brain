param(
  [string]$VaultPath = (Get-Location).Path
)

$ErrorActionPreference = "Stop"

if (-not (Test-Path $VaultPath)) {
  throw "Vault path does not exist: $VaultPath"
}

$vaultName = Split-Path $VaultPath -Leaf
$username = $env:USERNAME

Write-Host "OpenBrain one-click setup" -ForegroundColor Cyan
Write-Host "Vault path: $VaultPath"
Write-Host "Username:   $username"
Write-Host "Vault name: $vaultName"

$textExt = @(".md", ".txt", ".json", ".yaml", ".yml", ".ps1", ".cmd", ".py", ".sh")
$files = Get-ChildItem -Path $VaultPath -Recurse -File | Where-Object { $textExt -contains $_.Extension.ToLower() }

$updated = 0
foreach ($file in $files) {
  try {
    $raw = Get-Content -Raw -LiteralPath $file.FullName -Encoding UTF8
  } catch {
    continue
  }

  $new = $raw.Replace("<YOUR_WINDOWS_USER>", $username).Replace("YourVault", $vaultName)
  if ($new -ne $raw) {
    Set-Content -LiteralPath $file.FullName -Value $new -Encoding UTF8
    $updated++
  }
}

Write-Host ""
Write-Host "Setup complete. Updated files: $updated" -ForegroundColor Green
Write-Host "Next: open this folder as your Obsidian vault."
