# /daily-ai-maintenance

Run the full daily AI upkeep flow in one command.

## What it does

1. Imports Claude export from `Downloads/conversations.json` (if present)
2. Organizes Claude chat notes and dashboard metadata
3. Normalizes AI session metadata across `* — AI Session.md` notes

## Run command

```powershell
powershell -ExecutionPolicy Bypass -File "H:\My Drive\Personal\2. P Areas\Second Brain V2\.claude\scripts\daily_ai_maintenance.ps1"
```

## Notes

- Safe to run multiple times.
- If no `Downloads/conversations.json` exists, import is skipped and the rest still runs.
