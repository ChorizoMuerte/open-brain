# /normalize-ai-sessions

Normalize `* — AI Session.md` notes so metadata stays consistent across Claude/Gemini/Ollama/Cursor logs.

## What it fixes

- Missing frontmatter fields: `para_bucket`, `ai_providers`, `source_channel`, `status`
- Missing required tags: `session-log`, `ai-workflow`, `para/<bucket>`
- New session files that were created before template defaults were applied

## Run command

```powershell
python "H:\My Drive\Personal\2. P Areas\Second Brain V2\.claude\scripts\normalize_ai_sessions.py"
```

## Output

- Prints summary: `X updated, Y unchanged`
- Lists each updated file and which fields/tags were added

## When to run

- After creating/importing session notes
- After bulk edits/refactors
- Before reviewing dashboards that depend on Dataview metadata
