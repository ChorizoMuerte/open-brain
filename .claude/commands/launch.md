# /launch — Rob's Daily Startup (full)

**Full launch:** **Claude Code** + normal **vault filesystem** work **and** optional **Obsidian UI** help (bring Obsidian forward when Rob wants it). This is the default “I’m starting my day” command.

For **Claude only** (vault connected, **no** Obsidian window/CLI navigation), use **`/claude`**. For **Gemini** + same operational startup + terminal `gemini`, use **`/gemini`**.

Run this at the start of any session. Does the following in order:

## Step −1 — Vault anchor + read order (do this first, every launch)

**Model check (2026-06-12+):** If Claude Code shows *"Fable 5 is currently unavailable"*, your `~/.claude/settings.json` still points at `claude-fable-5`. Fix: set `"model": "claude-opus-4-8"` (HUE: `C:\Users\<YOUR_WINDOWS_USER>\.claude\settings.json`). See `3. Resources/AI.md` § Fable suspension.

**Active vault = Second Brain V2** — detect platform and use the matching root:

| Platform | V2 vault root |
|----------|---------------|
| **Mac (darwin)** | `/Users/robschihl/Library/CloudStorage/GoogleDrive-rob@apexdenver.com/My Drive/Personal/2. P:Areas/Second Brain V2` |
| **Windows / HUE** | `H:\My Drive\Personal\2. P Areas\Second Brain V2` |

Shell launchers: Mac `launch` / `ogemini` use `$VAULT_V2` in `~/.zshrc`; HUE `launch` uses `$VAULT` in PowerShell `$PROFILE`.

1. **All file reads and writes target V2.** Never save session artifacts to legacy vaults (`Second Brain (macbook)`, `Second Brain (pc)`, `YourVault`). If cwd is wrong, `cd` to the V2 root above before any writes.
2. **First file read is `AGENTS.md` (V2 root)** — Rob's explicit launch order. Then `HANDOFF.md`, then today's daily note (Step 1).
3. Old vaults are read-only legacy. If you catch yourself about to write there, stop and re-anchor to V2.

## Step 0 — Sunday check

Check if today is Sunday. If it is, say:
> "It's Sunday — want to run the weekly review? Scans last 7 daily notes for open tasks, fixes, unextracted journal entries, and anything worth turning into a project. Ollama does the fuzzy analysis locally (no cloud credits)."
> Type **Y** to run, **N** to skip.

If Rob says Y, run:

```bash
python -X utf8 ".claude/scripts/weekly_review.py" --vault "."
```

(Run from the V2 vault root — `H:\My Drive\Personal\2. P Areas\Second Brain V2`. Ollama must be running for the project/blocker analysis — if it isn't, the report still works without it.)

Show Rob the terminal summary output. The full report is written to `1. 🎯 Second Brain🧠/Weekly Review YYYY-MM-DD.md` — tell him the note name so he can open it in Obsidian. Then continue to Step 0.1.

## Step 0.1 — Tailscale mesh check (Mac + HUE)

Ping both inference nodes and report a one-line status table. Set a session flag for Ollama routing:

```bash
# Mac / Linux
ping -c 1 -W 1 100.90.101.25 >/dev/null 2>&1 && echo HUE=up || echo HUE=down
ping -c 1 -W 1 100.70.218.84 >/dev/null 2>&1 && echo S20=up || echo S20=down
```

```powershell
# Windows / HUE
Test-Connection -ComputerName 100.90.101.25 -Count 1 -Quiet
Test-Connection -ComputerName 100.70.218.84 -Count 1 -Quiet
```

| Node | IP | Role |
|------|-----|------|
| HUE (Dwight) | `100.90.101.25` | Primary Ollama host |
| S20 | `100.70.218.84` | Fallback Ollama (Termux SSH :8022) |

**Session flag `OLLAMA_REMOTE`:** `hue` if HUE reachable; else `s20` if S20 reachable; else `none`. Use this in Step 2 and when routing private work to `/ollama`.

Then continue to Step 0.5.

## Step 0.5 — Obsidian (full launch only)

**Only for `/launch` —** skipped by `/claude` and `/gemini`.

Ask Rob:

> **Want Obsidian to jump to today’s daily?** (Uses Obsidian CLI if installed — `GEMINI.md` / Obsidian CLI skill.)

- If **Y** and `obsidian` is available on PATH: run from the V2 vault root (example): `obsidian daily:open`
- If **N**, CLI missing, or Rob says Obsidian is already on the right note: skip and give a wikilink to today’s daily instead (`[[YYYY-MM-DD]]`).

Then continue to Step 1.

## Step 1 — Daily context

Read today's daily note from `0. Inbox/YYYY-MM-DD.md` (use today's date).

Report back:

- What's in the `> [!tip] 🤖 Current Focus` callout
- Any unprocessed brain dump bullets worth flagging
- Any `#health` tagged entries that haven't been logged yet

## Step 2 — Ask about Ollama processing

After reporting the daily context, offer Ollama based on `OLLAMA_REMOTE` from Step 0.1:

**If `OLLAMA_REMOTE=hue` or `s20`:** ask Rob:

> **Ollama is available on {HUE|S20} via Tailscale. Run a systems check?** (no cloud)
>
> - 🎥 **YouTube queue** — bare YouTube URLs in last 7 daily notes + Inbox → transcripts → vault notes
> - 🏥 **Health log check** — `#health` / `#back-pain` / `#health/fainting` not yet in a log
> - 🧹 **Note cleanup** — orphaned notes, untagged captures, empty templates
>
> Type **Y** to run all, **Y youtube**, **Y health**, **Y cleanup** for specific ones, or **N** to skip.

**If `OLLAMA_REMOTE=none`:** say:

> **HUE and S20 are offline — Ollama unavailable this session.** Private work stays in Claude (no Gemini). Use cloud tools only for non-sensitive tasks.

On **Mac**, scripts in Step 3 that call Ollama must use the remote host (`100.90.101.25:11434` or S20 SSH) — see `ollama` skill. On **HUE**, local `localhost:11434` or `noknok` is fine.

## Step 3 — If Rob says Y (any variant)

Run the relevant scripts from `.claude/scripts/`. Redirect all output to log files — do NOT let stdout flood the context window. Report a one-line summary after each script completes.

- YouTube: `python ".claude/scripts/youtube_processor.py" >> ".claude/logs/youtube_processor.log" 2>&1 && echo "YouTube processor done" || echo "YouTube processor failed — check .claude/logs/youtube_processor.log"`
- Health: the health hook already handles this — just remind Rob to check the Fainting Log and Back Pain Log
- Cleanup: `python ".claude/scripts/cleanup_second_brain.py" >> ".claude/logs/cleanup.log" 2>&1 && echo "Cleanup done" || echo "Cleanup failed — check .claude/logs/cleanup.log"`

Ensure `.claude/logs/` exists before running: `mkdir -p ".claude/logs"`

## Step 4 — Context check

Run `/context` and report the usage percentage in one line. If above 60%, suggest `/compact` before starting heavy work. If above 80%, strongly recommend it.

## Step 4.5 — API / quota routing (Claude + Gemini)

**Every `/launch` session** — after context check, confirm which tools are available:

| Priority | Tool | Mac command | HUE command | Use for |
|----------|------|-------------|-------------|---------|
| 1 | Claude Code | (this session) | (this session) | Vault ops, multi-file, tools/MCP |
| 2 | Gemini Pro | `gemini -m gemini-2.5-pro` or **`ogemini`** boot | **`OgeminiPro`** | Cross-check, plans, research (non-sensitive) |
| 3 | Gemini Flash | `gemini -m gemini-2.5-flash` | **`Ogemini`** | Quick Q&A, summarize; **fallback when Pro quota hit** |
| 4 | Ollama | `/ollama` → HUE `100.90.101.25:11434` or S20 SSH | **`noknok`** | Journal, health, finance, private |
| 5 | Cursor | handoff prompt | handoff prompt | Visual diff, single-file polish |

**If Claude reports API/quota exhausted:** use Gemini Pro then Flash per table above; use **`/ollama`** (remote on Mac) for anything sensitive — never Gemini for journal/health/finance.

**If BOTH Gemini aliases hit limits:** tell Rob this is likely **wrong Gemini auth tier** (CLI showing "Code Assist for individuals"), not a depleted paid plan — see `GEMINI.md` § Auth & quota troubleshooting. Do not burn the session retrying Pro in a loop; switch to Flash once, then report auth fix needed.

**Cross-check habit:** before risky multi-file deploys, run one **`OgeminiPro`** review (or **`Ogemini`** if Pro blocked). Log result under `## Gemini cross-check` in today's AI session note.

## Step 5 — Hand off

After processing, tell Rob what was done and what his active focus should be for this session.
