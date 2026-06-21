---
aliases:
  - "✱ AI"
cssclasses: [hide-properties]
ace: atlas
title: "MF — AI stack (master file)"
mf_role: stack-master
md_role: stack-master
md_summary: "Commander for tool prefs, model routing, and one-liners; extension masters defer here for tables."
tags:
  - hub
  - ai
  - master-file
related:
  - "[[Dwight HUB]]"
  - "[[Home Lab HUB]]"
  - "[[🏠 Home]]"
  - "[[System Paths]]"
  - "[[HANDOFF]]"
  - "[[AGENTS]]"
  - "[[CLAUDE]]"
  - "[[GEMINI]]"
  - "[[OLLAMA]]"
  - "[[MF-AI]]"
updated: 2026-06-10
para_bucket: resources
status: active
---

# AI

> [!abstract] 📍 [[🏠 Home]] · [[🏠 Home#Archives|Archives]]

Central home for AI tools, workflows, and endpoints.

## MF — Stack master (this file)

**Naming:** In this vault, **MF** means **master file**. Use MF as the default term across governance and AI notes. A small compatibility layer remains (`md_role`), but that is only a migration bridge, not preferred wording.

| `mf_role` (`md_role` legacy) | Files | Job |
| :--- | :--- | :--- |
| **session-master** | `HANDOFF.md` | What is happening *right now*; mirror one line to daily Current Focus. |
| **rules-master** | `AGENTS.md` (+ `AGENTS_*.md` annexes) | Vault-wide rules, privacy, structure — every agent obeys. |
| **stack-master** | **This `AI.md`** | Models, tools, commands, “which AI for what” — **single source** so `CLAUDE` / `GEMINI` / `OLLAMA` do not duplicate tables. |
| **extension-master** | `CLAUDE.md`, `GEMINI.md`, `OLLAMA.md` | Tool-specific behavior on top of the stack master. |
| **workflow-annex** | `AGENTS_WORKFLOWS.md` | Session logging format and workflow detail under AGENTS. |

**Read order for agents:** `HANDOFF` → `AGENTS` → **`AI` (this MF)** → `CLAUDE` / `GEMINI` / `OLLAMA` as needed. **Creating or renaming notes:** also read [[Vault Naming & Change Registry]] (no `✱` prefix on new files).

**Filename aliases (tools unchanged):** Thin **`MF-*.md`** notes are the preferred browse layer next to canonical files (`CLAUDE.md`, `AGENTS.md`, ...). **Repo root** (`YourVault/`) keeps matching stubs/aliases so tools work when the workspace is the parent folder. Claude Code / Cursor keep using canonical non-prefixed filenames. **Always edit this `AI.md`**, not a stub/alias.

### MF exception policy (strict)

Use `MD` only in these cases:

- Medical context (`Dr ... MD`, `MD/NP`)
- Legacy compatibility (`md_role` metadata and archived legacy alias references)
- Historical quote preservation in archived transcripts
- Technical markdown-format references (`.md`)
- External IDs/acronyms where `MD` is not a naming-convention token

Everything else should use `MF` wording.

> [!abstract] Route → [[HANDOFF|Session]] · [[AGENTS|Rules]] · [[CLAUDE]] · [[GEMINI]] · [[OLLAMA]] · [[Task Management HUB|Todos]] · [[AI Architecture HUB|Citadel]]

## ✅ Start Here (Fast)

1. Need to choose a model/tool now? -> go to **Which AI for What**
2. Need command lines? -> go to **Vault Editing (Local AI)**
3. Need Claude chat maintenance commands? -> go to **Claude chat archive upkeep**
4. Need long-term strategy? -> go to **Tool choices (living)** and **Roadmap**

---

## 🌐 Live Endpoints (HUE)

| Service | Local | Remote (Tailscale) |
|---------|-------|--------------------|
| **Open WebUI** — voice chat + RAG | [localhost:3000](http://localhost:3000) | `http://<TAILSCALE_IP>:3000` |
| **Ollama API** — raw model access | [localhost:11434](http://localhost:11434) | `http://<TAILSCALE_IP>:11434` |
| **AnythingLLM** — vault Q&A | [localhost:3001](http://localhost:3001) | `http://<TAILSCALE_IP>:3001` |

> Store real Tailscale IP in [[System Paths]] — not here.

---

## 🎙️ Voice Workflow (WhisperFlow → Open WebUI)

**On any device:**
1. Open [Open WebUI](http://localhost:3000) (or Tailscale URL on phone)
2. Activate WhisperFlow → speak
3. Text drops into chat → send
4. Toggle speaker icon to hear response back

**On walks (iPhone):**
- Open browser → Tailscale URL → same flow
- Or: Reins app for quick Ollama chat (no vault context)

See [[HUE — Remote Access Workflow]] for full setup.

---

## ⌨️ Vault Editing (Local AI)

```shell
ogemini        # Mac: Gemini CLI in Second Brain V2 + auto AGENTS.md boot (see [[Gemini CLI Mac Setup — Second Brain V2]])
noknok    # open HUE personal AI router (chat + vault search + auto-routing)
aider          # open aider in vault — qwen3-coder-vault (18B, 32k ctx)
robclaude      # open Claude Code (cloud, more powerful)
```

### Claude Code slash commands (type in robclaude session)

| Command | Alias | What it does |
|---------|-------|--------------|
| `/sweep` | `/sync` | Vault sweep — context load → Ollama tag scan (last 7 daily notes) → Gemini Drive check → handoff update. Skips if already run today. Logs every run to `Sync Log.md` with agent signature. |
| `/launch` | — | Full daily startup with Obsidian jump + Ollama systems check |
| `/claude` | — | Same as `/launch`, skip Obsidian UI |
| `/gemini` | — | Gemini lane startup |

> Note: Claude Code keybindings only support UI actions — slash commands can't be bound to a hotkey directly. Use Windows Terminal snippet or AutoHotkey if you want a one-key `/sweep` trigger.

Bare **`noknok`** on Windows: your user **Path** must include the folder that contains `noknok.cmd` — full path, GUI steps, and no-PATH fallback in [[System Paths]] (section *noknok*).

**When to use each:**
- `noknok` — free, private, default for chat and vault Q&A
- `aider` — local file editing and diffs
- `robclaude` — complex multi-file work, research, tool chains

### Claude chat archive upkeep

Run after importing Claude export data:

```powershell
python "H:\My Drive\Personal\2. P Areas\Second Brain V2\.claude\scripts\organize_claude_chats.py"
```

Normalize AI session metadata (Claude/Gemini/Ollama/Cursor):

```powershell
python "H:\My Drive\Personal\2. P Areas\Second Brain V2\.claude\scripts\normalize_ai_sessions.py"
```

Run full daily AI maintenance in one command:

```powershell
powershell -ExecutionPolicy Bypass -File "H:\My Drive\Personal\2. P Areas\Second Brain V2\.claude\scripts\daily_ai_maintenance.ps1"
```

Push **one** note into a Drive project folder (uses `drive_path` + optional `drive_export_name` in frontmatter; no Google API):

```powershell
python "H:\My Drive\Personal\2. P Areas\Second Brain V2\.claude\scripts\push_drive_mirror.py" --file "H:\My Drive\Personal\2. P Areas\Second Brain V2\0. Inbox\YYYY-MM-DD.md"
```

Semantic vault search (local, nomic-embed-text + ChromaDB):

```powershell
python "H:\My Drive\Personal\2. P Areas\Second Brain V2\.claude\scripts\vault_semantic_search.py" search "your query"
python "H:\My Drive\Personal\2. P Areas\Second Brain V2\.claude\scripts\vault_semantic_search.py" ingest
```

If you forget where this lives, search in Obsidian for:
- `organize_claude_chats.py`
- `Claude Chats Dashboard`
- `import_claude_export.py`
- `normalize_ai_sessions.py`
- `daily_ai_maintenance.ps1`
- `push_drive_mirror.py`
- `AI Sessions HUB`

---

## 🧠 Which AI for What

### Cost priority (always check this first)

| Tier | Tool | Billing | Use first for… |
|------|------|---------|----------------|
| **Work-covered** | Gemini CLI | `rob@apexdenver.com` Google Workspace — $0 to you | Research, web-aware tasks, cross-checks, meeting recaps |
| **Flat-rate sub** | Claude Code (`robclaude`) | Monthly sub — no per-call cost | Complex vault work, multi-file ops, tool chains |
| **Flat-rate sub** | Cursor Pro | Monthly sub — no per-call cost | IDE editing, visual diffs, Cmd+K, markdown preview |
| **Free / local** | Ollama (`noknok`, `aider`) | Local compute | Private/sensitive content, offline, drafts |
| **Per-call ⚠️** | Brave Search MCP | Credits consumed per search | Only when Gemini web-awareness is insufficient |
| **Per-call ⚠️** | Codex CLI (`codex`) | `OPENAI_API_KEY` — paid per call | Only when GPT-4.1 code review / parallel subagents clearly outperform Claude |

**Rule: exhaust Gemini → Claude/Cursor → Ollama before touching Brave Search MCP or Codex CLI.**

### Gemini model tier (flat Workspace plan — use Pro by default)

| Depth | Model | When |
|-------|-------|------|
| **Deep** | `gemini-2.5-pro` | Research, plans, cross-check, long analysis — default |
| **Quick** | `gemini-2.5-flash` | Fast single Q&A, reformat, skim summary |
| **Legacy** | `gemini-2.0-flash` | Fallback only if 2.5 unavailable |

Switch: `gemini --model gemini-2.5-pro` · Set default in `~/.gemini/settings.json`.

### Routing table

| Task | Use | Model |
|------|-----|-------|
| Research, web lookup, current events | **Gemini CLI** | `gemini-2.5-pro` |
| Cross-check / verify plans | **Gemini CLI** | `gemini-2.5-pro` |
| Google meeting recap + action list | Gemini + Drive (`rob@apexdenver.com`) | `gemini-2.5-pro` |
| Quick single Q&A or reformat | **Gemini CLI** | `gemini-2.5-flash` |
| Complex vault work, multi-file ops | Claude Code (`robclaude`) | — |
| **Long autonomous coding / large migrations** | Claude Code (`robclaude`) | **`claude-opus-4-8`** (Fable fallback — see below) |
| **Finance analytics, document-heavy work (PDFs, charts)** | Claude Code (`robclaude`) | **`claude-opus-4-8`** |
| **Multi-day autonomous sessions, scientific / deep research** | Claude Code (`robclaude`) | **`claude-opus-4-8`** |
| IDE editing, diffs, markdown preview | Cursor Pro | — |
| Chat / Vault Q&A | `noknok` (local, free) | Ollama |
| Edit / create vault notes | `aider` (local) or `robclaude` | Ollama / Claude |
| Voice thinking session | Open WebUI + WhisperFlow | Ollama |
| Quick vault Q&A | `noknok` or AnythingLLM | Ollama |
| **Semantic vault search (offline)** | ChromaDB + `nomic-embed-text` (local) | Ollama embeddings |
| Private/sensitive notes | Ollama local only | qwen3 |
| Live web search (Gemini insufficient) | Brave Search MCP — load/remove per session | — |
| GPT-4.1 code review / second-opinion | **Codex CLI** (`codex`) | GPT-4.1 |
| Multi-agent parallel coding workflows | **oh-my-codex** (`omx $team`) | GPT-4.1 |

> [!warning] Fable 5 **suspended** (2026-06-12) — use Opus 4.8
> Anthropic disabled **`claude-fable-5`** for all users on 2026-06-12 (US export-control directive). **`launch` / `robclaude` will fail** if `~/.claude/settings.json` still sets `"model": "claude-fable-5"`.
> **HUE default (2026-06-13):** `"model": "claude-opus-4-8"` in `C:\Users\<YOUR_WINDOWS_USER>\.claude\settings.json`. Switch in-session: `/model claude-opus-4-8` or `/model claude-opus-4-6`.
> When Fable returns, reassess vs Opus cost; see [Anthropic statement](https://www.anthropic.com/news/fable-mythos-access).

### Rate-limit or quota hit

1. If Claude/Cursor hit limits — **switch to Gemini CLI** (work-covered, no quota concern).
2. Stay local for sensitive content — Ollama per `AGENTS.md` privacy table.
3. **Shell tip (Windows):** run `gemini` from a parent folder without an apostrophe (e.g. `C:\Users\<you>\Documents\Obsidian`) if path parsing fails.

**Detail:** [[GEMINI]] (extension master). Mac launcher: [[Gemini CLI Mac Setup — Second Brain V2]].

---

## Accessibility Notes

For low-friction use:
- Keep prompts short and single-purpose
- Ask for one step at a time when overloaded
- Prefer command blocks over long prose
- Use this note as a router, not as a long read

---

## Tool choices (living)

**Rule:** one command, one job — when you repoint a script or rename a workflow, edit this subsection the same day so agents do not inherit stale intent.

| Lane | Tool | Role |
|------|------|------|
| Natural chat + navigation (you talk, it finds files) | `noknok` (HUE) / `robclaude` | Default when thinking out loud |
| Local, diff-based file edits | **aider** (Ollama) | Explicit `/add` paths; great when *another* agent drives aider against your DB or repo |
| Local chat + voice + light RAG | Open WebUI (+ WhisperFlow) | Thinking sessions, optional vault RAG when wired |
| Vault Q&A workspace | AnythingLLM | Ingest + workspace chat |
| Local **agent** runtime (shell/tools/MCP — if you adopt it) | OpenClaw + Ollama *(evaluate)* | Add a row here when you run `openclaw onboard`: gateway on/off, model id, workspace path |
| **Creator App Project** (alias: Creator Hub; Nostream + nginx on HUE; code in `C:\Users\<YOUR_WINDOWS_USER>\projects\creator-hub`) | **Cursor Pro** (repo edits) + **Gemini CLI** (protocol/research) + **Ollama** (private ideation) | Detail + compose overrides: [[Creator App Project — HUE build & AI routing]] |

When you spiral or stack too many experiments, **[[HANDOFF]]** is the single “what is true *right now*?” surface — mirror one line to today’s daily note `Current Focus` when you change direction.

### Daily note — AI session blurb (copy-paste)

Paste under **Notes** (or a callout) when you try a new tool or change wiring:

```markdown
> [!example] AI / tools — session log
> - **Date:** YYYY-MM-DD
> - **Tried / changed:**
> - **Privacy:** local-only / cloud / mixed
> - **Model or provider:** (e.g. ollama/name)
> - **Works / failed because:**
> - **Follow-up:** (link note or HANDOFF bullet)
```

---

## 🤖 AI Stack

| Layer | Tool | Status |
|-------|------|--------|
| Local LLM server | Ollama — qwen3-coder-vault, qwen3, dolphin-llama3 | ✅ |
| Local embeddings | Ollama — `nomic-embed-text` | ✅ HUE — installed 2026-06-10 |
| Semantic search / vector DB | ChromaDB 1.5.9 (local) + nomic-embed-text | ✅ HUE — installed 2026-06-10; run `/semantic-search ingest` to index |
| Code repo knowledge graph | Graphify v0.8.37 (`graphify`) | ✅ HUE — installed 2026-06-10; repo scans pending |
| Voice chat UI | Open WebUI — [localhost:3000](http://localhost:3000) | ✅ |
| File editing | aider / noknok | ✅ |
| Vault Q&A (RAG) | AnythingLLM | ⚠️ ingest pending |
| Orchestration | Claude Code | ✅ |
| Cloud frontier model | Claude Opus 4.8 (`claude-opus-4-8`) — Fable suspended 2026-06-12 | ✅ |
| Research / verify | Gemini CLI | ✅ |
| Voice input | WhisperFlow (system-wide) | ✅ |
| Voice output | Open WebUI TTS (Web Speech API) | ✅ |
| Natural voice TTS | Kokoro / openedai-speech | ⏳ planned |
| Coding agent (GPT-4.1) | Codex CLI + oh-my-codex (OmX) | ⏳ install pending |

---

## 📂 Key Notes

### Setup & Config
- [[Dwight HUB]] — HUE system overview, all AI services
- [[HUE — Remote Access Workflow]] — SSH, Tailscale, phone access
- [[AnythingLLM Setup — Second Brain Assistant]] — vault RAG setup
- [[System Paths]] — IPs, paths, aliases
- [[Mobile Meeting Capture Workflow]] — phone-first meeting capture + ownership routing
- [[Task Routing Workflow]] — Obsidian middle-layer routing: work -> Google Tasks, personal -> Apple Reminders

### Strategy & Direction
- [[AI Vault Direction — North Star]] — how AI fits into the vault
- [[AI Decision Tree]] — detailed routing protocol
- [[AI Stack Infographic]] — visual overview
- [[AI Station]] — Obsidian plugin trials (Vault Intelligence next)
- [[AI Architecture HUB]] — Citadel build phases 1–4, MCP roadmap, security architecture
- [[Open Brain Master Plan]] — modular system plan, layering model, and contributor workflow

### Reference
- [[CODEX]] — OpenAI Codex CLI + oh-my-codex (OmX) extension master
- [[Claude]] — Claude-specific notes and workflows
- [[Claude Usage Tracker]] — API quota gauge
- [[Ollama Cleanup Prompts 2026-04-17]] — prompt library
- [[Obsidian AI Plugins — Triage 2026-04-17]] — plugin evaluations
- [[6. AI/AI Sessions/✱ AI Sessions HUB|✱ AI Sessions HUB]] — PARA-style index across Claude/Gemini/Ollama/custom session work
- [[5. Settings/Templates/✱ Template Usage Guide|✱ Template Usage Guide]] — which templates to use most vs park

---

## 🗺️ Roadmap

### 🆕 Active — initiated 2026-06-10

- [x] **Fable 5 → Opus 4.8 fallback** — Fable suspended 2026-06-12; HUE `~/.claude/settings.json` now `claude-opus-4-8` ✅ 2026-06-13
- [x] **Graphify — HUE** — v0.8.37 installed; extractions done: `asr-app` (710 nodes), `back-pain-dashboard`, `pkbot`, `creator-hub` (410 files); hooks in all 5 repos ✅ 2026-06-10
- [ ] **Graphify — Mac** — `pip install graphifyy` + repo scan; check Python 3 available
- [ ] **Graphify — S20** — Termux: `pip install graphifyy` if Python present; else park
- [x] **Local embeddings — HUE** — `ollama pull nomic-embed-text` ✅ 2026-06-10
- [ ] **Local embeddings — Mac** — `ollama pull nomic-embed-text` (ask-first device)
- [x] **ChromaDB — HUE** — 1.5.9 installed; `vault_semantic_search.py` script created; run `/semantic-search ingest` to index vault ✅ 2026-06-10
- [ ] **ChromaDB ingest** — first-run: `python .claude/scripts/vault_semantic_search.py ingest` (~10-20 min, incremental after)
- [ ] **Odysseus (PewDiePie)** — monitor only; hub note added [[Odysseus — PewDiePie Self-Hosted AI Workspace]]; revisit if agent/Deep Research layer matures

### Parked

- [ ] OpenClaw (or similar) — local agent eval: Ollama-only, gateway, vault workspace, log outcome in *Tool choices (living)* + daily note
- [ ] Local OSS meeting stack eval — replace Fireflies/Gemini-heavy flow with self-hosted meeting capture + summary pipeline
- [ ] Open WebUI — connect vault as knowledge base (RAG)
- [ ] Kokoro TTS — natural voice output via openedai-speech Docker
- [ ] AnythingLLM — complete vault ingest (`storage\documents`)
- [ ] Smart Connections plugin — in-Obsidian semantic search
- [ ] Vault Intelligence plugin — first AI Station trial
- [ ] Codex CLI + oh-my-codex — install (`npm install -g @openai/codex oh-my-codex`), set `OPENAI_API_KEY`, verify with `codex --help`, log outcome in *Tool choices (living)*

---

## 🧠 Memory Policy

Two memory layers exist. Use this table to decide which one an agent should write to — without it, history fragments across both.

| Layer | When to use | Examples |
|-------|-------------|---------|
| **SQLite MCP** (`memory.db`) | Time-series data, patterns, logs, events you want to query by date or aggregate | Pain levels, sleep scores, weekly energy, astrology transit log, decisions |
| **Memory Graph MCP** | Entities and relationships — facts about people, projects, and Rob's identity that persist across conversations | People (name, role, last interaction), active projects (status, next action), Rob's known preferences |

**Privacy gate:** Both DBs must stay local-only. DB path `%LOCALAPPDATA%\open-brain\memory.db` is outside the vault — confirm it is NOT in any synced directory and NOT tracked by git before Phase 3 runs.
