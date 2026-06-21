# push-drive-mirror

Copy **one** vault note into a Google Drive project folder using frontmatter (no Google API; needs Drive for Desktop path).

## Requirements (on the Obsidian note)

- `drive_path`: absolute folder, e.g. `H:\My Drive\1. R Projects\All Access therapy project`
- Optional `drive_export_name`: exact filename on Drive, e.g. `R- Round 2 Plan.md`
  - If omitted, script guesses `R-` vs `A-` from the folder path and uses the note filename stem.

## Run (PowerShell)

```powershell
python "H:\My Drive\Personal\2. P Areas\Second Brain V2\.claude\scripts\push_drive_mirror.py" --file "C:\path\to\Note.md"
```

Dry run:

```powershell
python "...push_drive_mirror.py" --file "C:\path\to\Note.md" --dry-run
```

## Doc

See [[Drive-Obsidian Sync Protocol]] → *Push-only bridge*.
