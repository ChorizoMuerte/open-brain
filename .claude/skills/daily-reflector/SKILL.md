# Daily Reflector Skill

## Purpose

Surface what's been written in daily notes so nothing slips. Two modes:

- **Quick scan** — any session start (called by `/launch` automatically)
- **Sunday Weekly Review** — deeper pass, Rob's designated laundry/sync day

## When to invoke

- `/daily-reflector` or `/launch` on any day → Quick scan mode
- `/daily-reflector` on Sunday, OR `/launch` detecting Sunday → Weekly Review mode

---

## Quick Scan (any day)

Scan the **last 3 daily notes** for:
- `#task` or `#todo` without `#completed` → log to `[[Task Inbox]]`
- `#fix` without `#completed` → flag for resolution
- `#journal` or `#dream-journal` → note if not yet extracted

Report in 3 bullet points or fewer. Do not flood context.

---

## Sunday Weekly Review

Rob's designated weekly review day (laundry day). No automation — Rob invokes this.

### Step 0 — Optional: drive_path maintenance nudge (quarterly)

If **`next_review` in `3. Resources/APEX drive_path maintenance.md` frontmatter is today or in the past**, add **one line** to the Sunday report (not a wall of text):

> `drive_path` straggler check due — see [[APEX drive_path maintenance]] (Option 2 triggers). Skip if Rob is not doing Drive work this week.

If the date is still in the future, **do not mention** this. Rob can snooze by bumping `next_review` in that file.

### Step 1 — Scan last 7 daily notes

File pattern: `0. Inbox/YYYY-MM-DD.md` for the past 7 days.

Collect:
- All `#task` / `#todo` without `#completed`
- All `#fix` without `#completed`
- Any `#journal` entries not yet in a `Journal DD Month.md` day note
- Any `#dream-journal` entries not yet extracted
- Any project names mentioned with blocking language ("waiting on", "stalled", "can't until", "delayed")
- Any bullet that sounds like a new project idea but hasn't been turned into a `🚀 Project Launch` note

### Step 2 — Check Task Inbox

Read `4. Archive/✱ Task Inbox.md`.
- Are any tasks there now resolved (should be `#completed`)?
- Are any tasks now clearly a project that needs a `🚀 Project Launch` note?

### Step 3 — Surface to Rob

Report in four sections — keep it scannable, not exhaustive:

```
## Sunday Review — YYYY-MM-DD

### Open Tasks
- [task] — from [[YYYY-MM-DD]]
...

### Open Fixes
- [fix] — from [[YYYY-MM-DD]]
...

### Needs Extraction
- #journal or #dream-journal entries sitting in daily notes unextracted
...

### Worth Turning Into a Project?
- [thing mentioned] — sounds like it could be a 🚀 Project Launch
...
```

### Step 4 — Ask one question

After the report, ask:
> **Any of these need action now, or should I update Task Inbox and we move on?**

Do not start executing tasks until Rob responds. Sunday review is a scan, not an execution sprint — unless Rob says go.

---

## Key files

| File | Role |
|------|------|
| `0. Inbox/YYYY-MM-DD.md` | Source of truth for weekly scan |
| `4. Archive/✱ Task Inbox.md` | Running task backlog |
| `5. Settings/Templates/🚀 Project Launch.md` | Template for promoting ideas to projects |
| `1. 🎯 Second Brain🧠/✱ Journal HUB.md` | Check if journal entries landed correctly |
| `1. 🎯 Second Brain🧠/✱ APEX drive_path maintenance.md` | `next_review` — quarterly nudge for optional `W`→`R` straggler grep (active notes) |
