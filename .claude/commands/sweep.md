# /sweep — Vault + Drive Sync Protocol

**Aliases:** `/sweep` (preferred) · `/sync` (also works — both commands run this same protocol)

Sweeps through recent notes, processes outstanding tags, and checks Drive structure. Run at the start of any session or anytime things feel out of sync.

Privacy rule (applies to all phases): **do not send journal, health, financial, or relationship content to Gemini or any cloud service.** Ollama handles anything sensitive locally.

---

## Phase 0 — Context load (always runs first)

### Already-run-today check (do this first)

Read `Second Brain (pc)/Sync Log.md` and check the **Last sync:** date at the top.

- If **Last sync** is **today's date** → tell Rob:
  > "A sweep was already run today by [agent from log]. Last run: [time/session link]. Want to run again anyway? (Y to continue / N to skip)"
  > If Rob says N, stop here. If Y, continue with all phases normally.
- If **Last sync** is a previous date → continue automatically, no prompt needed.

### Context load steps

1. Read `Second Brain (pc)/HANDOFF.md` — get current state and last agent's message.
2. Check today's daily note (`0. Daily/YYYY-MM-DD.md`):
   - If it exists: read the `> [!tip] 🤖 Current Focus` callout and any brain dump entries.
   - If it does **not** exist: create it now using the correct daily structure (nav bar, Current Focus callout, Todo, Notes, Brain dump sections). Do not use a random template — build the structure directly. Verify the file opens correctly before continuing.
3. Report back in this format:

> **Sync — Phase 0 complete**
> - HANDOFF: [one-line status]
> - Daily note: [exists / created]
> - Current Focus: [contents of callout, or "empty"]
> - Open items from brain dump: [count and brief list, or "none flagged"]

Then continue to Phase 0.5 automatically.

---

## Phase 0.5 — Write-time clippings ingest

Scan `Second Brain (pc)/Clippings/` for any files **added since the last sync date** (from `Sync Log.md` — compare file creation dates).

**Privacy gate (enforced before reading any body):**
1. Read the clipping's **title and frontmatter tags only** first.
2. Classify the note's privacy tier using `✱ Clippings Schema Map.md`.
3. If tier = **Ollama only** → do NOT read the body; flag the note title for Rob's manual review.
4. If tier = **Claude OK / Public** → proceed.

**For each eligible clipping:**
- Identify the matching hub page from `✱ Clippings Schema Map.md`.
- Read the first 200 words of the clipping body to extract a one-line summary.
- Append a new entry to the hub page under `## Clippings Digest` (create the heading if absent — append only, never overwrite):
  ```
  - [[Clipping Title]] — one-line summary (clipped YYYY-MM-DD)
  ```
- **Confirm with Rob before writing** if this is the first hub write of the session.
- Log each ingest action in today's AI session note.

**Report format:**

> **Phase 0.5 complete — [N] new clippings found**
> - Ingested: [[Title]] → [[Hub page]]
> - Deferred (Ollama-only tier): [titles, no body read]
> - No matching hub: [titles, flagged for Rob]

Then continue to Phase 1 automatically.

---

## Phase 1 — Ollama: weekly note scan

Scan the **last 7 daily notes** in `0. Daily/` (sorted by name descending, take the top 7). For each note, extract every line that contains an action tag.

### Tag workflow map

| Tag | Workflow |
|-----|----------|
| `#fix` | Flag as open fix if `#completed` is NOT on the same line |
| `#todo` / `#task` | Flag as open item if `#completed` is NOT on the same line |
| `#health` | Check if a matching entry exists in health log notes — flag if not yet routed |
| `#momnotes` | Check if entry has been logged or actioned — flag if raw capture only |
| `#backproject` | Flag for routing to back surgery / spine project notes |
| `#question` | Flag as unanswered — surface for Rob to decide |
| `#Thought` | Flag if the thought is substantial enough to become a note — ask Rob |
| `#Project` | Check if it's linked to an existing project note — flag if orphaned |
| `#vent` / `#journal` / `#Emotional` | Capture only — no action required, just acknowledge |
| `#dream-journal` | Capture only — log to journal HUB if not already there |

### How to run

Use Ollama locally (qwen3:latest) to scan each note and extract the tagged lines. Build the prompt as a batch — do not call Ollama once per note.

```bash
cat > /tmp/sync_scan_prompt.txt << 'PROMPT'
/no_think
You are scanning Obsidian daily notes for action tags. For each line below, identify:
1. The tag (e.g. #fix, #health, #todo)
2. Whether #completed appears on the same line (yes/no)
3. The note date it came from
4. The line content (truncated to 100 chars)

Return a markdown table with columns: Date | Tag | Completed? | Line content

Notes content:
[PASTE_NOTES_HERE]
PROMPT
powershell -ExecutionPolicy Bypass -NonInteractive -File ".claude/scripts/ollama_query.ps1" -Model "qwen3:latest" -Prompt "$(cat /tmp/sync_scan_prompt.txt)"
```

Read the last 7 daily notes, concatenate their content, replace `[PASTE_NOTES_HERE]` with it, then run.

### After Ollama responds

Report findings to Rob grouped by tag type. Then ask:

> **Phase 1 complete — [N] open items found.**
> Which would you like to action now?
> - Type tag names to process (e.g. `health momnotes`) 
> - Type `all` to process everything
> - Type `skip` to move to Phase 2

For each item Rob approves: apply the tag workflow (route to correct note, mark `#completed` in-place per CLAUDE.md § Task and fix completion tagging, log in today's AI session note).

---

## Phase 2 — Gemini: Drive structure check

> **Privacy gate:** only proceed with Drive content that is non-sensitive — project structure, folder names, PARA organization, naming conventions. Do NOT pass daily notes, journal entries, health data, or financial info to Gemini.

### What to check

1. **Notes with `drive_path` frontmatter** — verify the path still matches the H: drive structure. Known convention: folders use **R prefix** (e.g. `H:\My Drive\2. R Areas\APEX HUB folder ✱🗂️`) as of 2026-04-21. Flag any `drive_path` that still has a W prefix (old).

2. **New notes since last sync** — scan notes modified in the last 7 days that have `source: Google Drive` or are in APEX/project folders. Check if they're missing `drive_path` frontmatter that they should have. Reference: `1. 🎯 Second Brain🧠/✱ APEX Drive PARA Map.md`.

3. **Naming conventions** — check notes in the APEX cluster against the convention:
   - APEX Master Files: `A- MF- <Name>.md`
   - Rob Master Files: `R- MF- <Name>.md`
   - Metadata fields: `drive_path` (absolute folder path), `drive_export_name` (optional)

4. **Push queue** — if any notes have been updated and have `drive_path`, ask Rob if he wants to run push-drive-mirror:

```powershell
python "Second Brain (pc)/.claude/scripts/push_drive_mirror.py" --dry-run
```

Show the dry-run output first. Only run the real push if Rob confirms.

### Gemini handoff (for Drive org work)

If Rob wants Gemini to do deeper Drive organization work, guide him to open a Gemini CLI session:

```powershell
cd "H:\My Drive\Personal\2. P Areas\Second Brain V2"
gemini
```

Then tell Gemini to:
1. Read `HANDOFF.md` and `1. 🎯 Second Brain🧠/✱ Drive-Obsidian Sync Protocol.md`
2. Read `1. 🎯 Second Brain🧠/✱ APEX Drive PARA Map.md` for the current intended structure
3. Inventory H: drive against the PARA map and flag gaps
4. Log all findings in today's AI session note under `### Gemini — Drive Sync`

Reference docs for Gemini:
- `Second Brain (pc)/1. 🎯 Second Brain🧠/✱ Drive-Obsidian Sync Protocol.md` — naming rules, push-only bridge, template management
- `Second Brain (pc)/1. 🎯 Second Brain🧠/✱ APEX Drive PARA Map.md` — current PARA map, triage queue, H: paths
- `Second Brain (pc)/.claude/commands/drive-apex-lane-a.md` — Lane A execution protocol

Report Phase 2 findings before moving on.

---

## Phase 3 — Handoff update

After Phases 1 and 2 are complete (or skipped):

1. **Update `HANDOFF.md`** Active block:
   - Last updated: today's date
   - Left by: Claude (or whichever agent ran this)
   - Status: 🟢 Safe to continue
   - Focus: one-line summary of what sync found and what's next

2. **Update today's daily note** `> [!tip] 🤖 Current Focus` callout — one line, one wikilink to today's session note.

3. **Log in today's AI session note** (`6. AI/Claude Chats/YYYY-MM-DD — AI Session.md`):
   - Create from `5. Settings/Templates/🤖 AI Workflow Session.md` if it doesn't exist
   - Append a `### Claude — /sync` section with:
     - Phase 0: daily note status
     - Phase 1: tag scan summary (N items found, N processed, N deferred)
     - Phase 2: Drive check summary (N notes checked, N flagged, push run yes/no)
     - Any open items punted to parking lot

4. **Append one row to `Second Brain (pc)/Sync Log.md`** — always, every run, no exceptions:

   Find the table in `Sync Log.md` and append:
   ```
   | YYYY-MM-DD | [phases run, e.g. 0, 1, 2, 3] | [N found] | [N processed] | [ran / skipped / flagged N] | [Claude/Gemini/etc] | [[YYYY-MM-DD — AI Session]] |
   ```

   Also update the `**Last sync:**` line at the top of the file to today's date.

   If `Sync Log.md` does not exist, create it first using this structure:
   ```markdown
   ---
   title: Sync Log
   mf_role: system-log
   tags: [system, sync, log]
   cssclasses: [hide-properties]
   ---

   # Sync Log

   Running log of every `/sync` run. Updated automatically at the end of each sync.

   **Last sync:** YYYY-MM-DD

   ---

   ## Log

   | Date | Phases run | Items found | Items processed | Drive check | Agent | Session note |
   |------|------------|-------------|-----------------|-------------|-------|--------------|
   ```

---

## Quick reference: what /sync does

| Phase | Tool | What it checks |
|-------|------|----------------|
| 0 — Context | Claude | HANDOFF.md + today's daily note |
| 0.5 — Clippings ingest | Claude (privacy gate) | New clippings → hub pages (append only) |
| 1 — Note scan | Ollama (local) | Last 7 days of daily notes, tag workflows |
| 2 — Drive check | Gemini + Claude | Drive naming, drive_path metadata, push queue |
| 3 — Handoff | Claude | HANDOFF.md + daily Current Focus + session log + **Sync Log** |
