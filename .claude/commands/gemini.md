# /gemini — Gemini startup (vault + skills context; no Obsidian UI)

**Gemini lane:** same **operational startup** as **`/claude`** (vault-connected, **no** Obsidian window/CLI navigation), plus **how this vault expects work to be structured** and how to open an interactive **Gemini CLI** session pointed at the vault.

## Gemini framing (say once)

> **Gemini:** public research, non-sensitive structuring, coding help, Claude/API overflow — **`GEMINI.md`** + **`AI.md`**. Do **not** send journal, health, finances, or relationship content to Google.

## Vault + policy pointers (read as needed; do not dump private notes into cloud)

- V2 `HANDOFF.md` (vault root)
- V2 `AGENTS.md`
- V2 `3. Resources/AI.md`
- V2 `GEMINI.md`
- V2 `CLAUDE.md` *(cross-check / logging habits)*
- **Skills (Claude Code):** V2 `.claude/skills/` — Gemini CLI does not auto-load these; mirror intent when working in `gemini`.

## Step 0 — Load vault context (Gemini-specific, runs before launch.md)

Before following launch.md, read these three files and report a one-paragraph context summary:

1. V2 `HANDOFF.md` — current focus, left by whom, status
2. V2 `AGENTS.md` — vault rules, privacy policy, routing
3. V2 `3. Resources/AI.md` — model routing + **Ogemini / OgeminiPro** aliases

Report back: active task, open `#fix` items from today’s daily, and which Gemini tier to use (**OgeminiPro** default; **Ogemini** if Pro quota hit).

## Operational startup (same as `/claude`)

Follow **`.claude/commands/launch.md`** **in order**, but **skip entirely**:

- `## Step 0.5 — Obsidian (full launch only)`

## Start Gemini CLI (Rob’s own terminal)

Use a normal shell (not the flaky agent-wrapped PowerShell if that breaks). **Working directory** should be `Second Brain (pc)` so paths and `GEMINI.md` resolution match **`GEMINI.md`**.

**HUE (example paths — adjust if your checkout differs):**

```powershell
cd "H:\My Drive\Personal\2. P Areas\Second Brain V2"
gemini
```

**Mac:** see `GEMINI.md` for `PATH=... gemini` note.

For **abstract** plan review without pasting private vault text:

```powershell
OgeminiPro -p "Review this plan for risks and omissions: [concise summary]" -o text
# If Pro limit reached:
Ogemini -p "Review this plan for risks and omissions: [concise summary]" -o text
```

Interactive deep work: `OgeminiPro` · quick tasks: `Ogemini` · see `GEMINI.md` § Auth if both show limit reached.
