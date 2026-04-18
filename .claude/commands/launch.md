# /launch — Daily Startup

Run this at the start of any session. Does the following in order:

## Step 1 — Daily context
Read today's daily note from `3. Daily/YYYY-MM-DD.md` (use today's date).
Report back:
- What's in the `> [!tip] 🤖 Current Focus` callout
- Any unprocessed brain dump bullets worth flagging
- Any `#health` tagged entries that haven't been logged yet

## Step 2 — Ask about Ollama processing
After reporting the daily context, ask the user exactly this question:

> **Would you like Ollama to run a systems check?**
> This will scan your recent notes and run the following with your local AI (no cloud):
> - 🎥 **YouTube queue** — find bare YouTube URLs in your last 7 days of daily notes + Inbox, fetch transcripts, process into vault notes
> - 🏥 **Health log check** — find any `#health` / `#back-pain` / `#health/fainting` entries not yet in a log
> - 🧹 **Note cleanup** — flag orphaned notes, untagged captures, empty templates
>
> Type **Y** to run all, **Y youtube**, **Y health**, **Y cleanup** for specific ones, or **N** to skip.

## Step 3 — If user says Y (any variant)
Run the relevant scripts from `.claude/scripts/`:
- YouTube: `python ".claude/scripts/youtube_processor.py"`
- Health: the health hook already handles this — remind the user to check the Fainting Log and Back Pain Log
- Cleanup: `python ".claude/scripts/cleanup_second_brain.py"`

## Step 4 — Hand off
After processing, tell the user what was done and what their active focus should be for this session.
