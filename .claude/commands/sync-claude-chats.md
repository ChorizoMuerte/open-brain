# /sync-claude-chats

Sync claude.ai conversations from the browser into the Obsidian vault.

## Before running

Remind Rob: **Chrome must be fully closed** before running — Playwright needs exclusive access to the Chrome profile.

## Step 1 — Run the sync script

```powershell
python "H:\My Drive\Personal\2. P Areas\Second Brain V2\.claude\scripts\sync_claude_chats.py"
```

Stream the output. If playwright is not installed, the script installs it automatically on first run.

## Step 2 — Report results

After the script completes, report:

- How many conversations were new
- How many were updated
- Any errors (and what the error was)

## Step 3 — Log to today's AI session note

Append one line in today's AI session note:
`6. AI/Claude Chats/YYYY-MM-DD — AI Session.md`

Example:
`- Claude chat sync: N new, N updated`

## Troubleshooting

- **"No conversations found"** — Chrome was not fully closed, or the user is not logged into claude.ai. Ask Rob to close Chrome and try again.
- **Script breaks after a claude.ai update** — The API URL pattern `chat_conversations` may have changed. Check network requests in Chrome DevTools on claude.ai and update the filter strings in `sync_claude_chats.py`. Reference this in Open Brain for tracking.
- **Playwright not finding Chrome** — Confirm Chrome is installed at the default path; if not, update `channel="chrome"` to `channel="msedge"` or remove `channel` to use bundled Chromium.
- **Bot/human verification blocks automation** — switch to official export flow via `/import-claude-export` (export `conversations.json` from Claude settings, then import locally).
