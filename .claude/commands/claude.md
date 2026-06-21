# /claude — Claude startup (vault connected, no Obsidian UI)

Use when Obsidian is **already open** (or Rob does **not** want the agent to drive Obsidian windows / Obsidian CLI “open” commands). **Claude Code** still has full **vault filesystem** access under **Second Brain V2** — same as `/launch`, minus **Step 0.5**.

## Instructions

Follow **`.claude/commands/launch.md`** **in order**, but **skip entirely**:

- `## Step 0.5 — Obsidian (full launch only)`

Do **not** run Obsidian CLI or URI flows whose purpose is opening Obsidian or navigating its UI. If Rob wants a note surfaced, give a **wikilink** or vault-relative path.

Everything else matches **`/launch`** (Sunday → daily context → Ollama ask → scripts → `/context` → handoff).
