# Vault Reorg 2026-06-12 — reference rewrite (Phase 3)
# Rewrites path-style wikilinks + folder references after the PARA migration.
# Map source: 5. Settings\vault-reorg-2026-06-12-map.csv
$ErrorActionPreference = 'Stop'
$v = 'H:\My Drive\Personal\2. P Areas\Second Brain V2'
$oldFlat = [char]0x31 + '. ' + [char]::ConvertFromUtf32(0x1F3AF) + ' Second Brain' + [char]::ConvertFromUtf32(0x1F9E0)

# name (no ext) -> new folder (forward slashes, wikilink style)
$map = @{}
Import-Csv "$v\5. Settings\vault-reorg-2026-06-12-map.csv" | ForEach-Object {
    $dest = $_.dest -replace '\\', '/'
    if ($_.name -like '*.md') { $map[[IO.Path]::GetFileNameWithoutExtension($_.name)] = $dest }
    elseif ($_.name -ne 'People') { $map[$_.name] = $dest }
}
"Map entries: $($map.Count)"

$dvOld = 'FROM "' + $oldFlat + '"'
$dvNew = 'FROM "1. Projects" OR "2. Areas" OR "3. Resources" OR "4. Archive"'
$flatRegex = [regex]('{0}/([^/\]\|#"\r\n]+?)(\.md)?(?=[\]\|#"\r\n\)]|$)' -f [regex]::Escape($oldFlat))
$evaluator = {
    param($m)
    $name = $m.Groups[1].Value.Trim()
    if ($map.ContainsKey($name)) { '{0}/{1}{2}' -f $map[$name], $m.Groups[1].Value, $m.Groups[2].Value }
    else { $m.Value }
}

$targets = Get-ChildItem -LiteralPath $v -Recurse -Force -File |
    Where-Object { $_.Extension -in '.md', '.canvas', '.base', '.json', '.ps1', '.py', '.js', '.txt' } |
    Where-Object { $_.FullName -notmatch '\\\.aider|\\node_modules\\' } |
    Where-Object { $_.Name -ne 'vault-reorg-2026-06-12-map.csv' }

$changed = 0; $leftover = New-Object System.Collections.Generic.List[string]
foreach ($f in $targets) {
    $text = [IO.File]::ReadAllText($f.FullName)
    if (-not ($text.Contains($oldFlat) -or $text.Contains('0. Daily') -or $text.Contains('5. Settings') -or
              $text.Contains('4. ' + [char]::ConvertFromUtf32(0x1F916) + ' Computers') -or
              $text.Contains('0. ' + [char]::ConvertFromUtf32(0x1F4E5) + ' Inbox'))) { continue }
    $new = $text
    $new = $new.Replace($dvOld, $dvNew)
    $new = $new.Replace("$oldFlat/People/", '2. Areas/People/')
    $new = $flatRegex.Replace($new, $evaluator)
    $new = $new.Replace('0. Daily', '0. Daily')
    $new = $new.Replace('5. Settings', '5. Settings')
    $new = $new.Replace('4. ' + [char]::ConvertFromUtf32(0x1F916) + ' Computers', '6. AI')
    $new = $new.Replace('0. ' + [char]::ConvertFromUtf32(0x1F4E5) + ' Inbox', '00. Inbox')
    if ($new -ne $text) {
        [IO.File]::WriteAllText($f.FullName, $new)
        $changed++
    }
    if ($new.Contains($oldFlat)) { $leftover.Add($f.FullName.Substring($v.Length + 1)) }
}
"Files rewritten: $changed"
"Files still mentioning old flat folder (manual review): $($leftover.Count)"
$leftover | ForEach-Object { "  $_" }
