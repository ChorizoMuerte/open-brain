# List recent image files under common user folders (tax screenshot finder)
$roots = @(
    "$env:USERPROFILE\OneDrive",
    "$env:USERPROFILE\Documents",
    "$env:USERPROFILE\Downloads",
    "$env:USERPROFILE\Videos",
    "$env:USERPROFILE\Desktop",
    "$env:USERPROFILE\Pictures"
)
$sketch = Get-ChildItem -Path "$env:LOCALAPPDATA\Packages" -Filter "Microsoft.ScreenSketch_*" -Directory -ErrorAction SilentlyContinue |
    ForEach-Object { Join-Path $_.FullName "LocalState" }
$roots += $sketch
$ext = "*.png", "*.jpg", "*.jpeg", "*.webp", "*.gif"
$cutoff = (Get-Date).AddDays(-14)
$items = foreach ($r in $roots) {
    if ($r -and (Test-Path -LiteralPath $r)) {
        Get-ChildItem -LiteralPath $r -Recurse -Include $ext -File -ErrorAction SilentlyContinue |
            Where-Object { $_.LastWriteTime -ge $cutoff }
    }
}
$items |
    Sort-Object LastWriteTime -Descending |
    Select-Object -First 50 FullName, LastWriteTime, Length |
    Format-Table -AutoSize
