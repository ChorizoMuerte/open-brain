# /import-claude-export

Import Claude's official export (`conversations.json`) into Obsidian markdown notes.

## Why this path

Use this when browser automation gets blocked by bot checks.
It relies on Claude's official export file instead of scraping live sessions.

## Step 1 — Get the export file

In claude.ai:

1. Open **Settings**
2. Export your data
3. Save `conversations.json` (typically in `Downloads`)

## Step 2 — Run importer

Default location (`Downloads/conversations.json`):

```powershell
python "H:\My Drive\Personal\2. P Areas\Second Brain V2\.claude\scripts\import_claude_export.py"
```

Custom file path:

```powershell
python "H:\My Drive\Personal\2. P Areas\Second Brain V2\.claude\scripts\import_claude_export.py" --input "C:\path\to\conversations.json"
```

## Step 3 — Report results

After run, report:

- New conversations imported
- Updated conversations
- Unchanged conversations
- Output folder path

## Output

- Markdown files: `Second Brain (pc)/6. AI/Claude Chats/`
- Incremental state: `.official_export_manifest.json` in that same folder

## Troubleshooting

- **Input file not found** — verify the export finished and pass `--input`.
- **JSON parse error** — re-download export from Claude settings.
- **Unexpected format** — script expects either a top-level list or `{ "conversations": [...] }`.
