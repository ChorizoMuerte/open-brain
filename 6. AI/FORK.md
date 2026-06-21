---
title: FORK — My Personal Layer
cssclasses: [hide-properties]
tags: [meta, config, fork]
updated: 2026-05-14
---

# 🍴 FORK

> This file is **yours**. It lives inside the Second Brain template but is not part of the shared system — it's your personal config layer. Edit freely.
>
> When a new version of the template drops, or you compare forks, check this file first — it captures everything you diverged from the base.
>
> **Terminology:** Here **fork** means *your personal branch of the system* (this layer of settings, credits, and divergences) — not a **git fork** of this vault’s working tree. The [[#Upstream, credits, and open source]] table cites **reference and research repos**; it is not claiming this vault is a byte-for-byte copy or a submodule of them.
>
> **Who to thank:** This vault builds on other people’s work — the base template, open-source apps, and community plugins. The canonical list is in [[#Upstream, credits, and open source]] (and summarized from [[My Tech Stack]] under *Credits*). Update it when you adopt a fork, vendored script, or large borrowed workflow so credit does not get lost in chat history.

---

## Upstream, credits, and open source

**Purpose:** Track **sources of truth** and **inspiration** (not every dependency — use this for *human* attribution and license memory). For Obsidian, each community plugin is its own project; the [[#My Plugins]] table is the *inventory*; this table is the *credit line* for the template, major stacks, and anything you forked or adapted. **Deeper “who said what” and quotes** can stay in ordinary notes; this file is the rollup so a fork of your work (or a future you) still sees the headline credits.

| Source (project / author) | Relationship | License / terms | What we use | Link |
|---------------------------|-------------|------------------|-------------|------|
| **Tiago Forte** (Building a Second Brain, PARA) | Concept / vocabulary — not affiliated | His books and materials are commercial | “Second Brain” language, **PARA** as organizing idea alongside your own graph | [Forte Labs](https://fortelabs.com/) · [Building a Second Brain](https://www.buildingasecondbrain.com/) |
| **Zettelkasten (your practice in this vault)** | Evolved in your own notes, not a single import | n/a | Flat linking, permanent vs fleeting, how you process ideas in Obsidian | See [[2026-03-13 — Zettle casting folder layout with PARA structure]] (embeds your early method notes) and other notes you tagged for inspiration — search the vault for `Zettelkasten` |
| **Historical Zettelkasten (Luhmann et al.)** | Academic / traditional method (context only) | Public domain / varies by text | The name and classical workflow you may quote in notes | — |
| **ballred / obsidian-claude-pkm** | Community starter — **reference** (not a file-for-file copy of this vault) | *per [repo](https://github.com/ballred/obsidian-claude-pkm) license* | PARA + Claude Code layout **ideas**; named in e.g. `2026-03-13 — Obsidian folder system for Claude context management` | https://github.com/ballred/obsidian-claude-pkm |
| **Mario Padilla / claude-vault** | Open-source **CLI** — **research** + cited “closest” pipeline (exports → Obsidian markdown) | *per [repo](https://github.com/MarioPadilla/claude-vault)* | Discussed in [[2026-04-19 — Initial greeting]] as a possible foundation; your vault uses custom `.claude/`, session notes, and distribution — **no submodule** in this working tree | https://github.com/MarioPadilla/claude-vault |
| *(older community Obsidian “Second Brain” starter, if you ever name it)* | *optional* | *per upstream* | *only if you started from a downloadable template and still know the URL* | *add URL* |
| **Nielsen Norman Group** | Framework — tone of voice model | Commercial research (free articles) | 4-axis tone framework (Formal↔Casual, Serious↔Playful, Enthusiastic↔Matter-of-fact, Respectful↔Irreverent) used in `[[<Vault Owner> — Writing Voice Profile]]` | [nngroup.com/topic/tone-voice](https://www.nngroup.com/topic/tone-voice/) |
| **Forte Labs — AI Style Guide** | Framework — voice profile approach | Creative Commons / free article | Samples-over-descriptions pattern for prompting AI in personal voice; applied in voice profile prompt snippet | [fortelabs.com — How to Create an AI Style Guide](https://fortelabs.com/blog/how-to-create-an-ai-style-guide-write-with-chatgpt-in-your-own-voice/) |
| **Maestro-Orchestrate** | Open source — evaluated for orchestrator layer | Per repo license | CLI-native multi-agent orchestrator (Claude Code + Gemini CLI + Codex + Qwen); pattern documented in `[[AI Orchestrator Project]]` | [github.com/josstei/maestro-orchestrate](https://github.com/josstei/maestro-orchestrate) |
| **Ruflo (Claude Flow) / ruvnet** | Open source — evaluated, runner-up | Per repo license | 45k-star Docker-based orchestrator routing Claude + Gemini + Ollama; evaluated 2026-05-06 | [github.com/ruvnet/ruflo](https://github.com/ruvnet/ruflo) |
| **SwarmClaw** | Open source — evaluated | Per repo license | Provider-agnostic agent runtime with MCP support; evaluated 2026-05-06 | [github.com/swarmclawai/swarmclaw](https://github.com/swarmclawai/swarmclaw) |
| **Obsidian** | App | Proprietary; see [Terms & privacy](https://obsidian.md) | Editor, sync, community plugins | https://obsidian.md |
| **Obsidian community plugins** | Add-ons (each is a separate project) | *per plugin repo* (often MIT) | See [[#My Plugins]] + `.obsidian/community-plugins.json` | https://github.com/obsidianmd |

**When to add a row here**

- You merge or rebase a **new version** of the base template (note the version or commit in *Notes* if useful).
- You copy in a **script, skill, or workflow** from a repo, gist, or blog (link + license; one line *what changed* in *Notes* if you modified it).
- You adopt a **naming or routing pattern** from another PKM or Zettelkasten (optional row — *Relationship* = “inspired by”).

**Going forward (lightweight — not a second job)**

- **Notes stay primary:** If you **quote, paste, or label** a source in a zettel, that note is the evidence trail. Use tags or a `source::` (or similar) line in frontmatter *when it helps you find it later* — no extra bureaucracy required.
- **Roll up here when:** You **fork a repo**, copy a **large** script or workflow, or merge a **new** public template. One row + link; optional “what we changed” in the table or a child bullet.
- **MOC / index (optional):** If you ever want a single “Accreditations” map, it can be a one-page MOC with links to your labeled notes *and* a pointer back to this section — the rollup stays in **FORK** so agents and fork users know where to look.

**Stack-level detail (hardware, services, Ollama models):** The living inventory lives in **[[My Tech Stack]]**; keep this file for *provenance* and *people/projects*, not every runtime binary.

---

## 🔌 My Plugins

Update this table whenever you add, remove, or swap a plugin. Check it against the base template or other forks to see what's different.

| Plugin | ID | Status | Why I use it |
|--------|----|--------|-------------|
| Copilot | `copilot` | ✅ Active | AI chat inside Obsidian |
| Local REST API | `obsidian-local-rest-api` | ✅ Active | MCP bridge for Claude Code |
| Minimal Settings | `obsidian-minimal-settings` | ✅ Active | Theme config for Minimal |
| Admonition | `obsidian-admonition` | ✅ Active | Callout/admonition blocks |
| Style Settings | `obsidian-style-settings` | ✅ Active | Fine-tune Minimal theme |
| Custom Frames | `obsidian-custom-frames` | ✅ Active | Embed web apps (YouTube, Gmail) |
| Importer | `obsidian-importer` | ✅ Active | Import from Notion, Roam, Bear |
| Dataview | `dataview` | ✅ Active | Query notes like a database |
| Templater | `templater-obsidian` | ✅ Active | Advanced templates with logic |
| Calendar | `calendar` | ✅ Active | Visual calendar sidebar |
| Periodic Notes | `periodic-notes` | ✅ Active | Weekly/monthly notes |
| Tasks | `obsidian-tasks` | ✅ Active | Task queries across vault |
| Spaced Repetition | `obsidian-spaced-repetition` | ⏳ Install | SR flashcard review from vault notes — core Spanish drilling engine; [repo](https://github.com/st3v3nmw/obsidian-spaced-repetition) |
| Flashcards LLM | `obsidian-flashcards-llm` | ⏳ Install (needs Ollama) | Auto-generate SR flashcards from vocab notes using Ollama; [repo](https://github.com/crybot/obsidian-flashcards-llm) |

**Status key:** ✅ Active · ⏳ Install · ❌ Removed · 🧪 Testing

---

## ⚙️ My Settings Overrides

Things I changed from the base template defaults. Note the reason so future-you (or a fork reviewer) understands why.

| Setting | My Value | Base Default | Why |
|---------|----------|--------------|-----|
| *(add yours here)* | | | |

---

## 🗂️ My Folder Structure Changes

> Base template ships with: `00. Inbox / 1. 🎯 Second Brain🧠 / 5. Settings / 0. Daily / 6. AI / Clippings`

Changes I made:

- *(none yet — list any folders you added, renamed, or removed)*

---

## 🔀 Where I Diverge from the Base

Use this section to track meaningful forks — routing rules, AI stack changes, workflow tweaks. Useful when pulling in a template update or comparing with someone else's fork.

| Area | My Approach | Base Template | Notes |
|------|------------|---------------|-------|
| AI routing | Ollama-first (noknok), Claude Code for complex | Claude-first | Privacy + cost |
| Task routing | APEX = work tasks, Personal = rest | Single inbox | PARA split |
| Naming convention | MF-first naming in governance and project-control docs | Mixed legacy wording | Keep MD only for medical context + compatibility redirects |
| Sunday weekly review | `python -X utf8 .claude/scripts/weekly_review.py` from this vault; `/launch` Step 0; output under `1. 🎯 Second Brain🧠/Weekly Review YYYY-MM-DD.md` with optional Ollama fuzzy pass (see `daily-reflector` skill) | (none) | On-demand + scheduled local — no default paid API; see `AGENTS.md` |
| **Device privacy policy** | Any local device (Mac, HUE, S20, iPhone) can handle sensitive content via Ollama — no single-device restriction | S20-only for sensitive | Rewritten 2026-05-06; all devices in Tailscale mesh are trusted nodes |
| **Device registry** | Every device gets a Tailscale IP + role entry in `AGENTS.md`; any plugged-in computer is a full resource | Mac/PC only | Inclusive mesh model — see `AGENTS.md § Device Registry` |
| **Self-hosted dev server** | Caddy reverse proxy + Docker compose per app, bound to Tailscale IP only (not 0.0.0.0) — all apps accessible from any mesh device at `http://<TAILSCALE_IP>/<app>` | (none) | Pattern: `~/docker/<app>/docker-compose.yml` + `~/dev/<app>/` source; routes in `Caddyfile` |
| **Docker SSH pull fix** | Windows Task Scheduler helper (`docker-pull-helper.ps1`) runs pulls in interactive desktop session — bypasses `docker-credential-desktop` failure over SSH | (none) | Permanent fix — all future image pulls work 100% remotely via SSH |
| **Writing Voice Profile** | `[[<Vault Owner> — Writing Voice Profile]]` — NN/g 4-axis model, samples-first prompt snippet, register map, hard negatives list. Self-updating via weekly corpus extraction (planned Phase 3) | (none) | Framework: Nielsen Norman Group tone axes + Forte Labs sample-over-description approach |
| **AI Orchestrator** | Maestro-Orchestrate as conductor layer — dispatches tasks to Claude Code, Gemini CLI, Ollama, Codex natively. Claude Code can also kick Gemini via `gemini -p "..." &` directly | (none) | Researched 2026-05-06; also evaluated Ruflo (45k stars, Docker) and SwarmClaw (MCP-native) |
| **Security gate (Citadel)** | Shannon v1.2.0 scan required on all apps with server-side logic before Phase 3 proactive loops run | (none) | See `[[Dev Server Security + Shannon Plan]]`; Phase 2 closed 2026-05-06 (SQLite local-only verified) |
| **Cross-env file naming** | `A-` prefix = APEX work, `R-` prefix = Rob personal; type markers: `MF-`, `INDEX-`, `DATA-`, `REF-`, `DRAFT-`, `ARCH-`; enforced by `file_catalog.py` | (none) | Applies across Mac, HUE, Google Drive, S20 — see `[[Cross-Environment File System Project]]` |
| **File Storage & Sync Protocol** | Binary/media (photos, PDFs, video) master-live in Google Drive (H: rob@apexdenver.com) under PARA folders. Living documents exist in BOTH Drive AND V2 vault. Agents must update both in the same session. `drive_path:` frontmatter links vault note → Drive file. | (none) | Enforced as Rule 12 in `AGENTS.md § Critical Rules` + full section `AGENTS.md § File Storage & Sync Protocol` |

---

## 🔄 Template Sync Workflow

> **Rule:** Any meaningful update to this vault that would be useful to others should flow through this file and eventually to GitHub. Agents follow this automatically — see `CLAUDE.md` § Living documentation.

### The pipeline

```
Second Brain (active vault)     ←  authority: always Obsidian + MF files first (HANDOFF → AGENTS → AI → FORK, etc.)
        ↓  (when you add a plugin, change a rule, or improve a workflow)
   FORK.md  ← update the relevant section here first (including Upstream, credits, and open source when it matters)
        ↓  (if the story should match what strangers see on GitHub)
   README.md  in this folder  ← mirror the headlines / accreditations one-liner from FORK, not a separate invent-on-GitHub list
        ↓  (batch of changes worth sharing)
   git commit + push  ← see command below
        ↓
   Community forks can pull; GitHub is a mirror, not the source of truth
        ↓
   Last step: you say **yes** — public copy still matches the vault
```

`README.md` at the top of this folder documents the same **chain of command** in prose (read that section first for “beginning to end”).

### What counts as "template-worthy"

| Change type | Goes to template? | Where in FORK.md |
|-------------|:-----------------:|----------------------|
| New community plugin | ✅ | Plugin table |
| Settings override | ✅ | Settings Overrides |
| New folder or structural change | ✅ | Folder Structure Changes |
| Routing rule or AI workflow | ✅ | Where I Diverge |
| New `.claude/` script or slash-command step that others could reuse (e.g. `weekly_review.py`, `/launch` Sunday check) | ✅ | Where I Diverge + note the path in a one-line “how to run” in `AGENTS` or this file |
| Onboarding/setup checklists others must run on each device (plugins, formats, folders) | ✅ | Link under Distribution docs (`5. Settings/Distribution/...`) + mention in README |
| New upstream: fork, vendored file, or large borrowed workflow | ✅ | Upstream, credits, and open source (link + relationship + license) |
| Open Brain master-plan or module contract update | ✅ | Link and sync with `✱ Open Brain Master Plan` |
| Personal note content (journal, health, work) | ❌ | — |
| Private credentials, paths, IPs | ❌ | — |
| AI session logs | ❌ | — |

### When to push

No strict schedule. Push when you have a batch of template-worthy changes: after a plugin session, after a structural rethink, or when you'd want a fork user to have what you just built. **Before** you call the release “done,” glance at `README.md` (*Source of truth, chain of command, and the last “yes”*) and confirm it still matches `FORK` on credits — that’s the **last yes** in the chain.

### Git command (run from `YourVault/` root — not inside `Second Brain (pc)/`)

```bash
git add "Second Brain (pc)/FORK.md" \
        "Second Brain (pc)/.obsidian/community-plugins.json" \
        "Second Brain (pc)/CLAUDE.md" \
        "Second Brain (pc)/AGENTS.md"
git commit -m "template: <describe what changed>"
git push
```

---

## 📝 My Notes on This Template

Things I want to remember about why this vault is set up the way it is, for my own reference or to share with people who download the template.

*(Write freely here — this section is just for you.)*

---

## 🔗 Compare / Fork Resources

- Base template: *(add link when published)*
- My fork/repo: *(add link)*
- Other forks worth watching: *(add links)*
- **Attribution for upstream work (template + open source + inspiration):** [[#Upstream, credits, and open source]]

---

*Last updated by: Claude Code · 2026-05-06*

---

## 📋 Templates Added

| Template | Purpose |
|----------|---------|
| `🚀 Project Launch.md` | Brain dump → phased project. Stage field tracks idea→research→build→live→area. Drive mirror slot built in. |
| `🤖 AI Workflow Session.md` | Daily AI session log — one per day, all agents append |
| `🗂️ Project AI chat.md` | Per-project handoff for Claude Projects / isolated coding chats — vibe log + system map (`AGENTS.md` → Project AI chat file) |
