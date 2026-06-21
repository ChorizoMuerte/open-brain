---
title: "MF — Claude layer (extension)"
mf_role: extension-master
md_role: extension-master
mf_parent: "[[3. Resources/AI]]"
md_parent: "[[3. Resources/AI]]"
md_summary: "Claude/Cursor/Claude Code behavior — map only. Details in AGENTS.md and workspace CONTEXT.md files."
---

# CLAUDE.md — map

> [!abstract] Route → [[HANDOFF|Session]] · [[AGENTS|Rules]] · [[3. Resources/AI|AI Stack]] · [[GEMINI]] · [[OLLAMA]] · [[Task Management HUB|Todos]]

## Read order (every session)

1. `HANDOFF.md` — active task state and pending work
2. `AGENTS.md` — shared vault rules, privacy, device registry, tag routing, skill setup
3. `3. Resources/Vault Naming & Change Registry.md` — **when creating/renaming notes** (no `✱` prefix; Option A hub names)
4. `3. Resources/AI.md` — model defaults (Cursor, Ollama, Gemini) — **do not duplicate here**
5. Most recent `0. Inbox/YYYY-MM-DD.md` — today's context and Current Focus
6. Vault-root `CONTEXT.md` → workspace `CONTEXT.md` for the active task
7. Fallback if HANDOFF.md blank: `6. AI/Claude/CONTEXT.md`

## Claude's role

- Personal life management: journal, health, finance, sensitive vault ops
- Deep vault editing: default for complex multi-file ops (unless work-related — see `GEMINI.md`)
- Sensitive context: nuanced personal instructions when Ollama is unavailable

## Workspace routing

Full task → workspace routing table: vault-root `CONTEXT.md`.

| Workspace | Scope |
|-----------|-------|
| `ws-apex-ops/` | APEX Denver gym ops — staff, scheduling, events, members |
| `ws-apex-security/` | Apex Security consulting — website, blog, LLC, client work |
| `ws-product/` | Creator App, Games Arcade, software projects |
| `ws-content/` | Video, social, Creator Hub brand |
| `ws-life/` | Personal, journal, health, finance — hard privacy rules |

## Core rules (every session)

### Task and fix completion tagging

1. Change `- [ ]` to `- [x]`
2. Insert `#completed` after the action tag: `- [x] #task #completed rest of line`
3. Do not delete or rewrite the rest of the line; tag immediately, not batched
4. Full tag routing tree: `AGENTS.md § Tag Command Decision Tree`

### Brain dump — keep action tags in place

- Do **not** move `#fix`, `#todo`, or `#task` bullets unless Rob explicitly asks
- Use `#fix #completed` in-place when done
- AI session note = AI file-change logs + session narrative — not brain dump relocation
- Journal/vent compression: move to journal file, leave one stub line in brain dump:
  `Today's journal entries: [[Journal DD Month]]`

### Handoff protocol

Current Focus = **one wikilink bullet only**. Format:
```
> [!tip] 🤖 Current Focus — [[YYYY-MM-DD — AI Session|today's session]]
> Message left by Claude: one-line summary of what's next
```
Also update `HANDOFF.md` Active block every session. Every handoff: `Message left by: Claude / Cursor / Gemini / Ollama`.

### File creation logging

Every file created or modified → add a numbered wikilink (title only, no description) to today's AI session note.

### AI workflow logging

Multi-step sessions (8+ actions): keep daily note light (one Current Focus pointer); put all depth in `6. AI/Claude Chats/YYYY-MM-DD — AI Session.md` (from `🤖 AI Workflow Session.md` template).

## Living documentation — update when you work

| Trigger | Update what |
|---------|-------------|
| Cursor model, Ollama/Gemini defaults | `AI.md` only (single source) |
| Device rename, new device, path change | `AGENTS.md` Device Registry |
| New/changed privacy or routing rule | `AGENTS.md` (+ `GEMINI.md` if Gemini-specific) |
| New skill or workflow for Claude | Skills table below + workspace `CONTEXT.md` trigger |
| New coding project | `… — Project AI chat.md` (vault) + repo `AI-PROJECT-CHAT.md` |
| Changed Gemini procedure | `GEMINI.md` |
| Project milestone, next steps | `1. Projects/` note + AI session note |
| New MOC/dashboard (`hub` tag) | Add `cssclasses: [hide-properties]` in frontmatter |
| **Substantive session** | All three: `HANDOFF.md` Active block + today's daily Current Focus + today's AI session note |
| Template-worthy vault change | `FORK.md` plugin table or divergence log → flag for GitHub push |
| "How we work" going public | `FORK.md` → top of `README.md` |

## Available skills

Skills in `.claude/skills/` — setup and symlink instructions: `AGENTS.md § Skill Setup`.

| Skill | When to use |
|-------|-------------|
| `research` | Research, web lookup, find sources |
| `content-editing` | Writing, editing, rewriting vault notes |
| `obsidian-markdown` | Wikilinks, callouts, frontmatter, tags |
| `obsidian-bases` | `.base` database views |
| `json-canvas` | `.canvas` visual layouts |
| `obsidian-cli` | Drive a running Obsidian instance via URI |
| `defuddle` | Clean article markdown (prefer over raw WebFetch) |
| `tasks` | Task triage — APEX = work, Personal = rest |
| `ollama` | Local text via Ollama — ask-first Mac/iPad, default-on HUE |
| `check-work` | Cross-check plans with Gemini CLI before risky ops |
| `citadel` | Citadel phase status, open loops, next actions |
| `bypass-permissions` | Reduce Claude Code approval prompts |
| `daily-reflector` | Review daily notes, surface patterns, weekly review |
| `graph-weaver` | Connect notes with wikilinks, find orphans |
| `inbox-triage` | Process Inbox, route web clips, apply PARA |
| `metadata-guardian` | Vault health audit — orphans, broken links, tags |
| `context-synthesizer` | Synthesize across notes for briefings |
| `docx` | Create/edit/analyze `.docx` files |
| `pdf` | Extract, create, merge, split, or analyze PDFs |
| `pptx` | Create/edit presentations |
| `xlsx` | Create/edit/analyze spreadsheets |

## Key reminders

- **Shared-with-others content:** Do not read/edit unless Rob explicitly names the file this session (`AGENTS.md` → Privacy)
- **Project-scoped coding:** Read Project AI chat before deep implementation; update Vibe log after
- **Ollama routing, Gemini cross-check, auth troubleshooting, Cursor habits:** see `AGENTS.md`
- **Wikilinks** internal, markdown links external
- **Second Brain** notes live in PARA buckets `1. Projects`–`4. Archive` by `para_bucket` (migrated 2026-06-12) — no structural reorg without being asked
