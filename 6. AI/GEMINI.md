---
title: "MF — Gemini layer (extension)"
mf_role: extension-master
md_role: extension-master
mf_parent: "[[3. Resources/AI]]"
md_parent: "[[3. Resources/AI]]"
md_summary: "Gemini CLI workstation behavior; tables and API habits live in AI.md."
---

# GEMINI.md — Gemini CLI (active vault)

> **Canonical location:** `Second Brain V2/GEMINI.md` — **edit here**; `YourVault/GEMINI.md` is a repo-root stub for tools.  
> **MF role:** Extension master under the stack master **`AI.md`** (`md_role` kept as compatibility metadata).
>
> **Read order:** **`HANDOFF.md`** → **`AGENTS.md`** → **`3. Resources/AI.md`** → **`3. Resources/Vault Naming & Change Registry.md`** (when creating/renaming notes) → this file.

---
## Gemini’s role

Gemini CLI is your **powerhouse workstation** for:

- **Work-related tasks:** Primary agent for professional projects, business logic, and "deep work" execution.
- **Public research** and web-aware questions (high-speed, large-context research).
- **Default overflow when API limits hit:** When Claude, Cursor, or other paid APIs are **rate-limited, throttled, or quota-exhausted**, use **Gemini CLI** for the same *non-sensitive* work you would have sent to those tools (research, structuring, code help, plan review). **Do not** use Gemini for journal/health/finance; route those to Ollama only.
- **General coding help** (scripts, regex, Bash, Python) and multi-file code operations when Claude's API is unavailable or limits are reached.
- **Structuring** non-sensitive note content and building robust systems.
- **Cross-checking** Claude’s plan or answer on **big / risky** tasks (see `CLAUDE.md` — Living documentation & cross-check).

---

## Model Selection & Routing (Mandate)

### Gemini model tier (Sonnet/Opus split — apply every session)

| Use | Model | When |
|-----|-------|------|
| **Deep work** | `gemini-2.5-pro` | Research, cross-check plans, multi-step reasoning, long docs — anything you’d use Opus for |
| **Quick tasks** | `gemini-2.5-flash` | Fast lookup, single Q&A, quick reformat, summarize short text |
| **Legacy fallback** | `gemini-2.0-flash` | Only if 2.5 is unavailable or quota-hit |

**Default to `OgeminiPro` / `gemini-2.5-pro` when authed to Workspace Code Assist.** Downgrade to **`Ogemini` / Flash** when Pro quota hits or for speed-only tasks. On the personal **"Code Assist for individuals"** tier, Pro quota is tiny — fix auth first (`§ Auth & quota troubleshooting`), don't assume Workspace limits.

Switch model in CLI: `gemini --model gemini-2.5-pro` or set in `~/.gemini/settings.json`.

### HUE one-word aliases (PowerShell profile)

| Command | Model | When |
|---------|-------|------|
| **`OgeminiPro`** | `gemini-2.5-pro` | Default for deep work, cross-check, `/check-work` — same tier as table above |
| **`Ogemini`** | `gemini-2.5-flash` | Quick tasks + **fallback when Pro quota/limit reached** |
| `gemini` | CLI default | Interactive; read status bar for `/model` and `/quota` |

Case-insensitive in PowerShell (`ogeminipro` = `OgeminiPro`).

### Auth & quota troubleshooting (HUE — read when "limit reached" feels wrong)

**Symptom:** Both `OgeminiPro` and `Ogemini` show **limit reached** early; status bar says **"Gemini Code Assist for individuals"** or **`/upgrade`**.

**Cause:** Gemini CLI is on the **personal free tier** (`~/.gemini/settings.json` → `"selectedType": "oauth-personal"`), not your **Workspace** paid Code Assist license on `rob@apexdenver.com`.

**Fix (paste-ready — run in your own terminal, not agent-wrapped shell):**

```powershell
# 1) Re-auth — pick rob@apexdenver.com in browser
gemini
# Inside CLI: /auth → Login with Google → work account

# 2) If CLI asks for a project (Workspace accounts often do):
#    Get project ID from Google Cloud Console (APEX org) — enable "Gemini for Google Cloud API"
[Environment]::SetEnvironmentVariable('GOOGLE_CLOUD_PROJECT','YOUR_GCP_PROJECT_ID','User')
[Environment]::SetEnvironmentVariable('GOOGLE_CLOUD_LOCATION','global','User')
# Close and reopen terminal, then gemini again

# 3) Verify — status bar should NOT say "individuals /upgrade"
#    Pro: OgeminiPro -p "ping" -o text
#    Flash: Ogemini -p "ping" -o text
```

**June 2026 note:** Gemini CLI banner may warn that **Google One / unpaid tiers** migrate to **Antigravity CLI** by June 18. Workspace Code Assist Standard is a different path — fix auth first before assuming your paid plan is exhausted.

**Agent failover when Claude quota hit:** `/launch` Step 4.5 — use `OgeminiPro` → `Ogemini` → `noknok` (private).

### Task routing

1. **Work / Professional Projects:** `gemini-2.5-pro`.
2. **Public Research:** `gemini-2.5-pro`.
3. **Quick lookup / reformat:** `gemini-2.5-flash`.
4. **Local Code/Scripts:** Use local Ollama (`qwen3-coder:latest`) via the `ollama` skill.
5. **Private/Sensitive Content:** MUST use local Ollama (`qwen3:latest`) or the S20 node. Refuse to send to cloud.
6. **Third-party shared Drive (“Shared with me,” others’ shares):** Do **not** read, map, or modify unless Rob **explicitly** names the file or path in this session (`AGENTS.md` → Privacy).
7. **Claude Failover:** If Claude’s API expires or is throttled, Gemini takes over multi-file vault operations for both work and personal (non-sensitive) tasks. Use `gemini-2.5-pro`.
8. **Karpathy Loop (AutoResearch):** Act as the **Meta-Agent**. Use Gemini for strategy and analysis, but route experiment execution to local models.

---

## Karpathy Loop (AutoResearch)

When executing a Karpathy Loop (iterative agentic research):
- **Role:** Meta-Agent (Strategy & Orchestration).
- **Target:** Optimize a single "genome" file (e.g., `train.py`, `prompt.md`) against a scalar metric.
- **Workflow:** Use the `karpathy-loop` skill to generate directives and analyze experiment logs.
- **Sanity Check:** Never modify the "evaluation" logic, only the "genome".

---

## Privacy — what must not go to Gemini

- Replacing Claude for **multi-step vault file** work (Claude/Cursor/Cowork handle that)
- **Private** content — journal bodies, health, finances, relationships (see Privacy below)
- Piping **`cat sensitive_note.md | gemini`**

---

## Session startup — read these first (every session)

**Mac `ogemini` (automatic):** `launch-gemini` in `~/.zshrc` `cd`s into **Second Brain V2** and runs an interactive boot that attaches **`AGENTS.md` first**, then `HANDOFF.md`, then `AI.md`. See [[Gemini CLI Mac Setup — Second Brain V2]].

Manual one-shot (any platform):

```bash
cd "<VAULT_V2_ROOT>"
gemini --model gemini-2.5-pro -p "@AGENTS.md @HANDOFF.md What is my current focus and any open tasks or rules I should know before starting work?"
```

Then continue interactively. This replaces the stale "read HANDOFF.md first" reminder — it actually loads the files.

For a one-liner session summary before switching to interactive:
```bash
gemini --model gemini-2.5-pro -p "@HANDOFF.md Summarize: current focus, left by whom, next action. Under 3 bullets."
```

---

## How to invoke Gemini

**Mac — use `ogemini` (preferred):**

```bash
ogemini    # → Second Brain V2 + agent boot + interactive CLI
```

**Working directory:** For vault-related behavior, run from **Second Brain V2** root so GEMINI.md / agent files resolve:

```bash
cd "<VAULT_V2_ROOT>"
gemini
```

Mac V2 path (Google Drive): see [[Gemini CLI Mac Setup — Second Brain V2]].

**CLI paths** are listed in **`AI.md`** (single source). Summary:

- **HUE (PC):** `gemini` — npm global, on PATH  
- **Mac:** `PATH="$HOME/local/bin:$PATH" gemini`

**Claude Code daily startup (Gemini lane):** slash command **`/gemini`** — same operational flow as **`/claude`** (skips Obsidian Step 0.5 from **`/launch`**), plus Gemini framing and terminal `gemini` startup from `Second Brain (pc)` (see `.claude/commands/gemini.md`).

**Working directory:** For vault-related behavior, run from the repo root or **Second Brain V2** so any tool that loads `GEMINI.md` from cwd picks up this copy:

```bash
cd "<VAULT_V2_ROOT>"
gemini
```

(Adjust drive/path per device — Mac path in [[Gemini CLI Mac Setup — Second Brain V2]].)

### Cursor Agent terminal vs your own shell (HUE)

Sometimes **Cursor’s automated agent** hits a broken PowerShell wrapper when it tries to run commands — you may see parser errors that **do not** mean `gemini` is missing or forbidden on your PC.

**Use Gemini the normal way:** open **Windows Terminal** or **PowerShell** yourself (Start menu), `cd` into `Second Brain (pc)`, then run `gemini` / `gemini -p "…" -o text`. You can also use **Cursor’s Terminal** panel opened **by you** (`` Ctrl+` ``) — that is often the same as a normal shell and works when the **agent-invoked** run fails.

There is **no single command** that pipes Cursor chat + Gemini CLI + Ollama into one “super-agent.” They stay **separate tools**; **`AGENTS.md`** / **`AI.md`** say *when* to use which (Claude in Cursor/Cowork, `gemini` in the shell for public/cross-check, Ollama for local private text).

---

## Privacy — what must not go to Gemini

Everything sent to Gemini goes to Google’s servers.

| Content | Send to Gemini? |
|--------|------------------|
| Journal / therapy / intimate personal writing | **NO** |
| Health, finances, relationships | **NO** |
| Full daily note text (focus bullets are usually OK if Rob consents) | **Ask first** — remind Rob it goes to Google |
| General research, public docs, generic coding | **YES** |
| Code/scripts without embedded secrets | **YES** |

If Rob asks you to ingest a **private** note, **refuse or confirm** before proceeding.

---

## Cross-check workflow

When Rob or `CLAUDE.md` calls for verification of a **plan** (not private data):

```bash
gemini -p "Review this plan for risks and omissions: [concise summary]" -o text
```

Keep prompts **abstract** — no paste of vault filenames with sensitive content unless Rob explicitly opts in.

---

## File creation logging

When you **create or modify** a vault file, log it in today's AI session note (`6. AI/Claude Chats/YYYY-MM-DD — AI Session.md`) as title-only `[[wikilinks]]`.
Do not append AI change logs to daily `### Notes:`.

## Handoff protocol

Read **`Second Brain (pc)/HANDOFF.md`** first (canonical). Then check today's `YYYY-MM-DD — AI Session.md` in `6. AI/Claude Chats/` for the day's full context.

Current Focus in the daily note = single wikilink bullet to that session note. Replace it (never append). See `AGENTS.md` → *Agent handoff location* for full protocol.

Every handoff must include: `Message left by: Gemini`.

---

## Quick reference

- Zettelkasten: `1. 🎯 Second Brain🧠/` — flat, `[[wikilinks]]`
- Daily notes: `0. Inbox/` — `YYYY-MM-DD.md`
- **Never store credentials** in markdown — password manager only
