---
title: "MF — AGENTS (rules master)"
mf_role: rules-master
md_role: rules-master
md_summary: "Vault-wide policies, device registry, privacy rules, and session workflow. Stack detail in AI.md."
---

# AGENTS.md — Vault Source of Truth

> [!success] ✅ YOU ARE READING THE CORRECT FILE — Second Brain V2
> **Vault:** `H:\My Drive\Personal\2. P Areas\Second Brain V2\AGENTS.md`
> **After this file read:** `HANDOFF.md` → today's `0. Inbox\YYYY-MM-DD.md` → tool file (`CLAUDE.md` / `GEMINI.md`).
> **All session writes go to V2.** If you opened from a different folder, re-anchor now.

> **Read by:** All AI agents (Claude, Gemini, Copilot, Cursor, Windsurf, and tools following the AGENTS.md standard).  
> **Step 0 — handoff:** Read **`HANDOFF.md`** first (canonical session master — the **only** file to paste when granting vault access). `YourVault/HANDOFF.md` is a stub when the workspace is the parent folder.  
> **Master-file chain (MF):** **`HANDOFF.md`** (session) → **`AGENTS.md`** (rules, this file) → **`AI.md`** (stack master) → **`CLAUDE.md`** / **`GEMINI.md`** / **`OLLAMA.md`** (extension masters).  
> **Not startup context:** `Claude Chats/claude.md` (chat index), `3. Resources/Claude.md` (resource hub), random zettelkasten notes — see HANDOFF § Give vault access.  
> **Outer-folder stubs:** `YourVault/` has matching stubs — always edit canonicals under `Second Brain V2/`.  
> **Living docs:** Agents update these markdown files in the same session when rules change.

**Second Brain — same-session mirror (non‑negotiable):** If you do **any substantive** work in this vault in a session (edits, new notes, config, template/plugin behavior, MFs, distribution docs), you **must** before stopping: **(1)** update the **Active Handoff** block in `HANDOFF.md`, **(2)** replace the **`> [!tip] 🤖 Current Focus`** two-line callout in **today’s** `0. Inbox/YYYY-MM-DD.md` (one line = next step; one line = who left it / pointer to `AGENTS.md` if needed), **(3)** append a session block to (or create) **`6. AI/Claude Chats/YYYY-MM-DD — AI Session.md`**. The daily note is the **human face** of the handoff; if it is stale, the runbook failed. The `📆 Daily` template now includes that callout; never leave a new daily at “Current Focus: -” with no `> [!tip]`.

**MF naming note:** use **MF (master file)** as default wording in vault docs. Keep `md_role` only as a compatibility field while migration is in progress.

## MF Naming Convention (global)

**Vault note titles & hubs:** canonical rules + change log → [[Vault Naming & Change Registry]] (read before creating/renaming notes or PARA moves). **No new `✱` prefix.**

- **Default term:** `MF` = Master File for governance, AI stack, and project-control language
- **Canonical tool filenames stay unchanged:** `HANDOFF.md`, `AGENTS.md`, `AI.md`, `CLAUDE.md`, `GEMINI.md`, `OLLAMA.md`
- **Legacy compatibility:** `md_role` remains as transitional metadata; legacy alias filenames are retired

### Allowed MD exceptions

- **Medical context only:** doctor credential/title usage (for example `Dr ... MD`) and clinical role shorthand (`MD/NP`)
- **Legacy compatibility only:** `md_role` metadata and archived references to former legacy aliases
- **Historical archives only:** quoted transcript text preserved as-written in chat archives
- **Technical format only:** `.md` extension or markdown-format references
- **External IDs/acronyms only:** upstream identifiers where `MD` is not used as a naming convention token

> [!abstract] Route → [[HANDOFF|Session]] · [[3. Resources/AI|AI Stack]] · [[CLAUDE]] · [[GEMINI]] · [[Task Management HUB|Todos]] · [[IT Ticket Queue|Tickets]]

---

## ⚡ Critical Rules — 60-second read

> These are the highest-impact rules. Full detail is in the sections below — read those when you need context.

1. **MF chain first:** Read `HANDOFF.md` → `AGENTS.md` → `AI.md` → tool file before any vault work
2. **3-part handoff (enforced):** Before stopping — (1) update `HANDOFF.md` Active block, (2) update today's `> [!tip] Current Focus` in `0. Inbox/YYYY-MM-DD.md`, (3) append block to today's AI session note in `6. AI/Claude Chats/`
3. **Task completion:** `- [ ]` → `- [x]` AND insert `#completed` after the action tag immediately
4. **Execute commands yourself:** Never paste a shell block and ask Rob to run it; use tools (PowerShell, Bash, MCP)
5. **Privacy gate:** Journal/health/finance/relationships → Ollama only, never cloud API
6. **No secrets in vault:** Passwords, API keys, tokens go in password manager only
7. **Wikilinks internal:** `[[note name]]` inside vault; standard markdown links for external URLs
8. **PARA folders (migrated 2026-06-12):** Notes live in `1. Projects` / `2. Areas` / `3. Resources` / `4. Archive` matching their `para_bucket` frontmatter — keep folder and frontmatter in sync; no new top-level folders without being asked
9. **Project AI chat:** Read `<Project> — Project AI chat.md` before deep implementation on any named project
10. **Citadel-first:** If task touches security/risk/onboarding, run Citadel check proactively
11. **Source attribution (enforced):** Any time you clone a repo, download a script, or copy a workflow from the internet → immediately add a row to `FORK.md § Upstream, credits, and open source` with: source name, original URL, local path, date, relationship (forked/vendored/inspired), and what was changed. Do this in the same session — never defer attribution.
12. **File storage & sync (enforced):** Binary/media files (photos, PDFs, video) and master living documents live in **Google Drive (H:)** as the single master. Any living document that exists in Drive must also have a parallel vault note in V2 (and vice versa). When an agent updates either copy, it must update the other in the same session.

---

## Core Rules
- All Second Brain notes live in the PARA bucket folders (`1. Projects`–`4. Archive`) per `para_bucket` — no reorganizing without being asked (flat folder migrated 2026-06-12 → [[Vault Reorg 2026-06 — Migration Plan]])
- `[[wikilinks]]` for internal links, standard markdown for external URLs
- **Never store secrets in vault notes** — password manager only
- Obsidian Sync is cloud (E2E encrypted) — treat vault content as cloud-accessible
- Devices sync via Obsidian Sync — daily astrology runs on Mac at 7:00 AM, HUE at 7:15 AM
- **Display preference (Rob):** when asking for actionable setup/config input, prefer **paste-ready blocks** (exact values/paths in copyable format), then a brief why/exceptions note.
- **Execute commands — never ask Rob to run them:** any shell command, server start, script, or tool invocation that is part of completing a task must be executed by the agent using its available tools (PowerShell, Bash, MCP, etc.). Never paste a command block and ask Rob to run it himself. This applies during `/launch`, skill flows, build steps, server restarts, and all other workflows. The only exception is interactive commands that require Rob's credentials or physical device access (e.g. `gcloud auth login`, phone-side steps).
- **Ask fast vs local before substantial tasks:** before starting any substantial note cleanup, writing, summarizing, or batch editing task, ask Rob: "Fast (Claude/Gemini) or local (Ollama — slower but offline/private)?" Rob often has time and prefers Ollama for notes/writing. Don't ask for tiny one-liner tasks — only for work that'll take more than a few seconds. Multi-file vault ops and tool chains requiring MCP stay in Claude regardless.
- **Proactively suggest Cursor handoff:** when finishing a task or planning next steps, if any sub-task fits Cursor's strengths (visual multi-file diff review, single-file Cmd+K edits, markdown polish with live preview), proactively give Rob a self-contained handoff prompt with repo path + concrete goals. Don't make him ask.
- **Build lightweight — system evolves with Rob:** build what's needed now, not what might be needed later. Templates should be easy to update; don't lock in structure prematurely. Everything must be findable, searchable, and stored in PARA. When Rob's workflow changes, update templates and governance docs in the same session. Add complexity only when Rob hits a real limit, not in anticipation of one.
- **Citadel-first for security scope:** if a task touches security/risk/onboarding hardening, proactively run a short Citadel check (skill workflow) without waiting for Rob to explicitly ask.
- **Skill Incubator — log repeated processes:** when you notice Rob doing the same multi-step manual process 3+ times (across sessions or within one), add it to [[Skill Incubator]]. Move it from Observed → Repeated → Candidate as occurrences stack up. Do not wait for Rob to ask.
- **`Clippings/` is immutable** — files in this vault's `Clippings/` are raw source archives; never edit, delete, or reformat them; treat as append-only ground truth for the wiki/hub layer above them.
- **Write-time ingest privacy gate** — before any agent reads a Clipping for hub routing, check the note's tags and content for sensitive markers (health, journal, finance, therapy, relationships); if found, skip cloud agents and defer to Ollama; never pipe sensitive Clipping content to any cloud API.

---

## Source Attribution Protocol

**Rule:** Any time an agent (or Rob, with agent assistance) clones a repo, downloads a script, copies a workflow, or vendors any external code into this vault or any project — **record it immediately** in `FORK.md § Upstream, credits, and open source`. Do not defer. Attribution gets lost in chat history; this table is the permanent record.

### What triggers a row

| Action | Triggers a row? |
|--------|----------------|
| `git clone` any external repo into `projects/` | ✅ Yes |
| Download a script, tool, or binary from the internet | ✅ Yes |
| Copy a workflow, template, or prompt pattern from a blog/GitHub | ✅ Yes |
| Fork a GitHub repo and modify it (e.g. Odysseus → HUE) | ✅ Yes |
| Install an Obsidian community plugin | ✅ Yes — add to `FORK.md § My Plugins` table |
| Vendor a file from a Stack Overflow answer or gist | ✅ Yes |
| Use an idea or naming convention from someone's PKM blog | ✅ Optional but encouraged |
| Personal code Rob wrote from scratch | ❌ No |

### Row format (for FORK.md Upstream table)

```
| Name / Author | Relationship | License | What we use + what we changed | URL |
```

- **Relationship options:** `forked`, `vendored`, `inspired by`, `reference`, `evaluated`
- **What we changed:** one line — e.g. "added Second Brain vault connector + HUE branding; removed bundled ChromaDB in favour of local instance"
- **Local path:** include in the row if the file lives in a specific repo path (helps future-you find it)

### Where to record

| Thing downloaded | Record in |
|----------------|-----------|
| Repo cloned as a project foundation | `FORK.md § Upstream` + note in relevant `Project AI chat.md` |
| Script dropped into `projects/` or `.claude/scripts/` | `FORK.md § Upstream` |
| Obsidian plugin installed | `FORK.md § My Plugins` |
| One-off file or gist | `FORK.md § Upstream` (one line is fine) |

### Why this matters

Rob changes project names and local paths over time (e.g. Atlas → HUE, overlay → integrated). Without a source registry, the original author and license disappear. This table ensures: (1) credit is preserved, (2) license obligations are trackable, (3) future-Rob knows where something came from even after the path changes.

---

## File Storage & Sync Protocol

**Rule (non-negotiable):** All binary and media files, plus any master living document, must follow the two-tier storage model below. When either copy is updated, the agent updating it must update the other in the same session.

### Tier 1 — Google Drive (H: rob@apexdenver.com) — single master for binaries

| File type | Lives in Drive | Never stored in vault |
|-----------|---------------|----------------------|
| Photos / screenshots | ✅ `Personal/` or `APEX/` PARA folder | ✅ (only wikilink thumbnail or note pointer) |
| PDFs / scanned docs | ✅ matching PARA folder | ✅ |
| Video files | ✅ matching PARA folder | ✅ |
| Raw spreadsheets / Excel | ✅ matching PARA folder | ✅ |
| Binary assets (fonts, zips, etc.) | ✅ | ✅ |

**Drive PARA root paths (H:)**
- `H:\My Drive\Personal\1. P Projects\` — active personal projects
- `H:\My Drive\Personal\2. P Areas\` — ongoing areas (including `Second Brain V2\`)
- `H:\My Drive\Personal\3. P Resources\` — reference, not active
- `H:\My Drive\APEX\` — APEX Denver gym / business

### Tier 2 — Vault note (V2) — parallel to every living document in Drive

A **living document** = a document that changes over time and serves as reference (protocols, strategy notes, checklists, tax docs, project plans, how-to guides). These must have both:
1. **Drive file** — the canonical signed/formatted version (Google Doc, PDF, or `.docx`)
2. **Vault note** — the working, wikilinked, PARA-tagged version in `Second Brain V2`

### Sync obligation (agent rule)

| Action | Agent must also |
|--------|----------------|
| Update a vault note that has a Drive counterpart | Update (or note the delta in) the Drive file in the same session |
| Update a Drive doc that has a vault counterpart | Update (or note the delta in) the vault note in the same session |
| Rob drops a binary/doc in Drive and tells an agent | Create/update the corresponding vault note; log the Drive path in the note's `drive_path:` frontmatter field |
| Create a new living document anywhere | Create both the Drive file AND the vault note before ending the session |

### `drive_path:` frontmatter convention

Every vault note paired with a Drive file must include `drive_path:` in frontmatter:
```yaml
drive_path: "H:\\My Drive\\Personal\\2. P Areas\\Second Brain V2\\..."
# or for Google Doc/Sheet links, use the URL:
drive_path: "https://docs.google.com/document/d/..."
```

If `drive_path:` is blank (`drive_path:`) or missing on a note that clearly has a Drive counterpart, add it before ending the session.

---

## PARA Navigation Bar (vault standard)

Every vault note should carry a **PARA nav bar** — a single `[!abstract]` callout immediately after the first heading that tells you where the note lives in the PARA hierarchy and links up to it.

**Format (standard — paste at top of note body, one line):**
```
> [!abstract] 📍 [[🏠 Home]] · [[🏠 Home#Projects|Projects]] · [[Parent HUB]]
```

| Bucket | Callout link to use |
|--------|---------------------|
| Projects | `[[🏠 Home#Projects\|Projects]]` |
| Areas | `[[🏠 Home#Areas\|Areas]]` |
| Resources | `[[🏠 Home#Resources\|Resources]]` |
| Archives | `[[🏠 Home#Archives\|Archives]]` |

**Multi-bucket note** (belongs in both Projects and Resources):
```
> [!abstract] 📍 [[🏠 Home]] · [[🏠 Home#Projects|Projects]] · [[🏠 Home#Resources|Resources]] · [[Parent HUB]]
```

**With related links** (append after PARA chain with `·`):
```
> [!abstract] 📍 [[🏠 Home]] · [[🏠 Home#Projects|Projects]] · [[Creator App Project MOC]] · [[Creator App Project — Project AI chat|AI chat]]
```

**Frontmatter requirement:** every note with a nav bar must also have `para_bucket: projects|areas|resources|archives` so Dataview queries on `🏠 Home` can surface it dynamically.

**Agent rule — when creating any note:**
1. Determine the PARA bucket from the note's content, tags, and hub linkage
2. Set `para_bucket:` in frontmatter
3. Add the nav bar callout immediately after the first `# Heading`
4. Include the immediate parent hub (`… HUB`) or MOC as the third link

**Audit:** `.claude/scripts/para_nav_audit.py` — scans vault for notes missing nav bar or `para_bucket`; outputs a fix report.

---

## Privacy (hard limits)

| Content type | Allowed tools | Notes |
|---|---|---|
| Journal entries, therapy notes | **Ollama (any local device)** | Never send to cloud — Mac, HUE, iPhone all OK |
| Health data, finances, relationships | **Ollama (any local device)** | Never send to cloud — Mac, HUE, iPhone all OK |
| Daily notes (structure, tasks, focus) | Claude, Ollama | OK for Claude to read/edit structure |
| Vault file operations | Claude / Cowork | Claude needs file access |
| Work code, scripts | Any tool | Not sensitive |
| Public research | Any tool | Not sensitive |
| **Credentials, API keys, passwords** | **Password manager only** | Never store in vault notes |
| **Third-party shared Drive / "Shared with me"** | **None (unless owner explicitly names item this session)** | Never touch by default |
| **External search (Brave MCP)** | **Load on demand only** | 1 call = 1 API credit; never always-on; remove after session |

**Security rules:**
- Never store secrets in vault notes — passwords, API keys, PINs, tokens go in a password manager
- If an agent encounters credentials in a vault file, warn the owner and suggest moving them
- Do not pipe private vault files into Gemini — it sends data to Google
- "Shared with me" files are out-of-bounds for every agent unless explicitly named this session
- **External-API MCPs** (Brave Search, etc.) consume billable credits per call — never leave connected during routine vault ops; always load/remove per session explicitly

---

## Email Routing

When drafting or sending email via Gmail MCP, use the correct account based on context:

| Account | Use for |
|---------|---------|
| `rob@apexdenver.com` | **Work** — APEX Denver business, outreach, events, permits, vendors, community partnerships |
| `schihlrob@gmail.com` | **Personal** — anything not APEX business |

Default to `rob@apexdenver.com`. Most things go through work. Only use `schihlrob@gmail.com` when the topic is explicitly personal (health, finances, non-work projects).

---

## Multi-Model Routing — Coding & Deployment Sessions

When Claude Code is running a coding or deployment task, split work across paid models automatically. Do not do everything in one model when a faster/cheaper model covers the step.

### Model assignment by task type

| Task | Model | Command |
|------|-------|---------|
| Complex multi-file edits, Docker, nginx, tool chains | **Claude Code** (this session) | — (current session) |
| Quick Q&A, reformat, summarize | **Gemini Flash** | `Ogemini` or `gemini -p "..." -m gemini-2.5-flash` |
| Cross-check plans, verify configs, research | **Gemini Pro** | `OgeminiPro` or `gemini -p "..." -m gemini-2.5-pro` |
| Private/sensitive content, offline | **Ollama** | `noknok` |
| Visual diffs, single-file edits, markdown preview | **Cursor Pro** | Cursor handoff prompt |

### `gemini` / `Ogemini` / `OgeminiPro` on HUE (this PC)

PowerShell profile (`C:\Users\<YOUR_WINDOWS_USER>\Documents\WindowsPowerShell\Microsoft.PowerShell_profile.ps1`) defines:

| Alias | Maps to | Role |
|-------|---------|------|
| `gemini` | `gemini.cmd` (no `-m`) | Interactive CLI — check status bar for account + plan |
| **`Ogemini`** | `-m gemini-2.5-flash` | **Default Gemini fallback** — high quota, fast |
| **`OgeminiPro`** | `-m gemini-2.5-pro` | Deep work / cross-check — lower daily quota on free tier |

**Target account:** `rob@apexdenver.com` (Google Workspace / Code Assist **Standard** — not personal "Code Assist for individuals"). If CLI shows the individuals plan, re-auth per `GEMINI.md` § Auth & quota troubleshooting.

**When Claude Code MUST use Gemini before finishing**

1. **New deployment setup** — after Dockerfile/docker-compose/nginx changes, run **`OgeminiPro`** cross-check; if quota error, retry **`Ogemini`**
2. **Plan with 5+ files changed** — **`OgeminiPro`** to spot omissions; Flash fallback OK for quick sanity check
3. **Security-relevant config** — auth middleware, firewall rules, nginx proxy headers — **`OgeminiPro`**

### Pattern (in any coding session)

```powershell
# Claude does the implementation work, then:
OgeminiPro -p "Review this [Dockerfile/nginx block/plan]: [paste key parts]" -o text
# If "limit reached" on Pro:
Ogemini -p "Review this [same summary]: [paste key parts]" -o text
```

Results go into the AI session note under `## Gemini cross-check`.

---

## Server Deployment (default for all projects)

**Default target:** `http://100.90.101.25` — Rob's HUE server, nginx via creator-hub Docker stack.

When Rob asks to put something on the server, deploy to this stack unless he specifies otherwise:

1. **Build** the site with `base: '/<slug>/'` in `vite.config.js`
2. **Copy** `dist/` to `C:\Users\<YOUR_WINDOWS_USER>\projects\creator-hub\nginx\<slug>\`
3. **nginx.conf** — add redirect, assets, and SPA location blocks (follow the `/games/` pattern in `creator-hub/nginx/nginx.conf`)
4. **docker-compose.yml** — add volume mount: `- ./nginx/<slug>:/usr/share/nginx/html/<slug>:ro`
5. **Recreate nginx:** `docker compose up -d --force-recreate nginx`
6. **Hub** — add a card to `creator-hub/nginx/hub/index.html` and increment the project count
7. **Verify:** `Invoke-WebRequest http://127.0.0.1:7777/<slug>/` returns 200

Accessible on Tailscale at `http://100.90.101.25/<slug>/`. No firewall changes needed — Caddy fronts nginx on port 80.

---

## Drive Mapping & Canonical File Structure

| Drive letter | Account | Use for |
|---|---|---|
| **H:** | `rob@apexdenver.com` | Primary / APEX work — default when Rob says "my Drive" or "H drive" |
| **G:** | `schihlrob@gmail.com` | Personal only |

**Google Drive MCP** is connected to `rob@apexdenver.com`. When Rob refers to Drive without specifying an account, default to H: / APEX.

**Canonical master structure** — Google Drive (H:) is the single source of truth. Every local drive, external drive, and thumb drive must mirror this layout before use:

```
[Root]
├── APEX/
│   └── APEX HUB folder/
│       ├── 0. Inbox/Dropbox/
│       ├── 1. A: Projects/
│       ├── 2. A: Areas/
│       ├── 3. A: Resources/
│       ├── 4. A: Archive/
│       ├── Coaching & Programs/
│       ├── Events/  Finance/  Marketing/  Operations/  Sales & Leads/  Templates/
└── Personal/
    ├── 1. P: Projects/
    ├── 2. P: Areas/
    ├── 3. P: Resources/
    └── 4. P: Archive/
```

**Sync rule:** New folders created in Drive first, then mirrored locally. Inbox/Dropbox is the landing zone — sort within 48h. When helping Rob organize files or connect a drive, default to this structure.

---

## Ollama Routing (enforced by device)
- **HUE (win32 / PC):** Ollama-first by default — use without asking
- **Mac:** Full resource — Ollama ask-first (not always-on), all other tools freely available
- **iPhone:** Full resource — Claude app, Obsidian, Tailscale; no Ollama, no terminal
- **iPad:** Read/write/capture via Obsidian; no Ollama, no terminal
- **S20:** Ollama inference node — general device, no special content restrictions

---

## Device Registry

| Nickname | Role | Vault Path |
|---|---|---|
| **Mac** | Primary dev laptop — full Claude Code + terminal resource | **Second Brain V2 only** — `/Users/robschihl/Library/CloudStorage/GoogleDrive-rob@apexdenver.com/My Drive/Personal/2. P:Areas/Second Brain V2/` — `ogemini`; legacy `Second Brain (macbook)` **retired 2026-06-11**; see [[Mac (Device)]] |
| **HUE** | Primary Windows workstation — Docker, Ollama, GPU inference | `H:\My Drive\Personal\2. P Areas\Second Brain V2\` |
| **Work PC** | Optional work machine | `C:\Users\<YOUR_WINDOWS_USER>\Documents\YourSecondBrain` |
| **S20** | Ollama inference node + web host candidate (Samsung Galaxy S20 FE) — Termux, general device, no content restrictions | Tailscale: `100.70.218.84` — Termux SSH + Ollama |
| **iPad** | Mobile read/write/capture | Obsidian iOS app via Obsidian Sync. No Ollama. No terminal. |
| **iPhone** | Full mobile resource — Claude app, Obsidian iOS, voice capture, Tailscale | Obsidian iOS app via Obsidian Sync. No Ollama. No terminal. |
| **Any plugged-in computer** | Treat as full resource when connected to Rob's Tailscale mesh | Context-dependent |

- Always refer to devices by nickname in notes, logs, and daily entries
- Persona notes live in `3. Resources/` — see [[Mac (Device)]], [[HUE (Device)]], and [[Work PC (Device)]]
- When adding a new device, add it here AND create a persona note

### Skills + Commands sync policy (enforced)

**Skills and commands are vault-first.** Always write new skills to `.claude/skills/<name>/SKILL.md` and commands to `.claude/commands/<name>.md` inside the vault — never directly to `~/.claude/skills/` or `~/.claude/commands/`. Obsidian Sync propagates them to all devices automatically.

**Each device needs a one-time symlink/junction setup** (see `CLAUDE.md` → Available skills → One-time setup). Once set, all future skills and commands are available on that device immediately after Obsidian Sync delivers them — no manual copy required.

**Device-specific exceptions:** If a skill or command is explicitly device-specific (e.g., a Windows-only PowerShell script wrapper), note it in the skill's frontmatter with `device: hue` or `device: mac`. Otherwise assume all-devices by default.

**If a skill is missing on a device:** check that the symlink/junction exists first. If Obsidian Sync hasn't delivered a recently-created skill yet, wait for sync or manually trigger a vault sync before assuming the skill needs to be recreated.

---

## Handoff Protocol

**Order of operations (enforced in `CLAUDE.md` + template):** you may do steps in any efficient order, but **all three** must exist before the session ends. Empty or placeholder Current Focus in today’s daily = incomplete handoff.

After substantive work:
1. Append session block to `6. AI/Claude Chats/YYYY-MM-DD — AI Session.md` (or create the day’s file from `5. Settings/Templates/🤖 AI Workflow Session.md`)
2. Update `HANDOFF.md` Active Handoff block
3. Replace the `> [!tip] 🤖 Current Focus` callout in today's daily (`0. Inbox/YYYY-MM-DD.md`) — **two lines max** in the callout (summary + “Message left by …”); do not accumulate old bullets; remove any legacy `Current Focus: -` one-liner
4. Ensure session frontmatter includes `para_bucket`, `ai_providers`, `source_channel`

**Sign-out trigger:** When Rob says goodbye, signs off, says he's heading out/to work/to bed, or any clear session-end signal — run the full handoff protocol immediately without being asked. Do not wait for an explicit "update my notes." Execute steps 1–3 below before responding. This is non-negotiable.

**Priority lane rule (for tangent-friendly sessions):**
- Keep a **Red Line** list in `HANDOFF.md` with 1-3 must-advance priorities.
- Keep a **Tangent Parking Lot** list in `HANDOFF.md` for relevant detours worth preserving.
- Tangents are allowed when useful, but must be logged to the parking lot and assigned one status: `capture only` / `promote next` / `park`.
- On handoff, always restate both lanes so momentum survives context switching.

Every handoff must include: `Message left by: Claude` / `Cursor` / `Gemini` / `Ollama`

**Current Focus format:**
```
> [!tip] 🤖 Current Focus — [[YYYY-MM-DD — AI Session|today's session]]
> Message left by Claude: one-line summary of what's next
```

**Copy/paste handoff rule (enforced):**
- Keep the daily `Current Focus` callout concise (pointer + one-line next step).
- If execution needs commands, place them in a linked runbook or session section as **paste-ready blocks** (no placeholders when values are known).
- Preferred pattern: Current Focus line points to the runbook/session block containing exact commands.

---

## File Creation & Session Logging

- Log every AI file create/modify in today's AI session note — **not** daily `### Notes:`
- Session note path: `6. AI/Claude Chats/YYYY-MM-DD — AI Session.md`
- Created from `5. Settings/Templates/🤖 AI Workflow Session.md` on first AI action of the day
- All agents append their session block — **never overwrite**

**Session block structure:**
```
### Claude — Topic
- What was done
- Decisions made
- Blockers / next actions
```

---

## Project AI chat file (every project)

**Purpose:** One long-lived markdown file per **project** so **isolated** AI contexts (Claude **Projects**, Gemini web chats, repo-only Cursor sessions, etc.) still receive the same **vision, system logic, and “where we left off”** as the Second Brain — without pasting the whole vault.

**Naming & placement**

| Project type | Where the file lives | Filename |
|--------------|----------------------|----------|
| Vault-native (work tracked mainly in the PARA buckets) | `1. Projects/` alongside other project notes | `<Project title> — Project AI chat.md` |
| Code repo **plus** vault hub | **Two copies to keep aligned:** (1) vault hub note for wikilinks + full narrative (2) **repo root** file for IDE / Claude Project upload | (1) `<Hub> — Project AI chat.md` in `1. Projects/`<br>(2) **`AI-PROJECT-CHAT.md`** at repository root |

**What goes in it (Rob + agents)**

- **Vision** — audience, north star, explicit non-goals  
- **System map** — components, data flow, trust boundaries (no secret values; pointer to password manager / `.env` keys only)  
- **Decisions log** — short dated bullets (ADR-lite)  
- **Current slice** — milestone + next step + blockers  
- **Vibe log** — newest first: 3–8 lines after each session so the next chat reads one file and catches up  
- **Paste zone** — optional snippets / exports worth keeping outside chat UIs  

**Template:** `5. Settings/Templates/🗂️ Project AI chat.md`

**Agent rule:** When Rob names a project you are implementing, **read** that project’s `* — Project AI chat` and/or repo **`AI-PROJECT-CHAT.md`** before large edits. **Append** the vibe log + refresh **Current slice** when direction or architecture changes (same session as MF handoff when the work was substantive).

---

## Task Tag Convention

Tags used in daily notes to signal actionable items. Agents must scan for these during any sync or update.

| Tag | Means | Owner | Action |
|-----|-------|-------|--------|
| `#task` | Open task — owner TBD | Rob or AI | Surface in Task Inbox; assign or push to a date |
| `#todo` | Alias for `#task` — same bucket | Rob or AI | Treat identically to `#task` |
| `#fix` | Something broken that needs fixing | Usually AI | Fix it or log it; mark `#fix #completed` when done |
| `#fix #completed` | Fix done | — | No action needed |
| `#task #completed` | Task done | — | No action needed |
| `#journal` | Journal brain dump — route to day note | Rob | Extract to `Journal DD Month.md` under `## YYYY` |
| `#dream-journal` | Dream entry — route to Dream Journal | Rob | Extract to Dream Journal HUB monthly section |
| `#idea topic: description` | Idea capture — note title is before `:` | Rob | Create `[[topic]]` note from `📋 Brain Dump Capture` template; replace line with `#idea-logged → [[topic]]` |
| `#question question text` | Question capture — derive title from question | Rob | Create `[[title]]` note from `📋 Brain Dump Capture` template; replace line with `#question-logged → [[title]]` |
| `#idea-logged` | Idea has been turned into a note | — | No action needed |
| `#question-logged` | Question has been turned into a note | — | No action needed |

**Tag format rules (enforced by agents):**
- Any `#task` or `#todo` bullet that is NOT already a `- [ ]` checkbox must be converted to `- [ ] #task` format when an agent processes it.
- Canonical 3D print tag is **`#3d-print`**. Aliases `#3-DPrint`, `#3dprint`, `#3Dprints`, `#3DPrint` all normalize to `#3d-print`. Use `#3d-print` when creating or tagging new items.
- `#implement` (or `#impliment`) = intent to build/integrate something new — treat as `#task` with project scope. Route to [[AI Architecture HUB]] if AI/tool-related.

**Brain Dump Capture convention** (established 2026-04-23, evolving):
- Rob writes `#idea topic: description` or `#question question text` in the brain dump
- AI creates a note in the matching PARA bucket (default `3. Resources/` for ideas/questions) using `5. Settings/Templates/📋 Brain Dump Capture.md`
- Note frontmatter: `status: open`, `source: [[YYYY-MM-DD]]`, `tags: [capture, idea/question]`
- Brain dump line is replaced with the `-logged` version + wikilink
- When a note is worked on and resolved, flip `status: open` → `status: done`
- Convention is intentionally evolving — Rob will refine tag names and template as he uses it
- **Digital signature:** any AI that responds to a `#question` (inline in brain dump or in the capture note) must sign its response in italics: `*— Model Name*` (e.g. `*— Claude Sonnet 4.6*`, `*— Gemini 2.5 Pro*`, `*— qwen3:latest*`)
- **Section intent:** `## Output` = the product being built (recipe, plan, answer, deliverable) — this grows as work happens; `## Chats` = conversation log, topic index, AI session links, rants — what led to the output. In simple cases `## Chats` may just be a summary or index of topics discussed.

**Unknown tags — build context before acting:** Rob's tagging system is emergent. When a tag appears that doesn't match the known convention above: (1) grep for all uses across the vault, (2) infer intent from context, (3) if still unclear, ask one clarifying question before logging a process for it. Never ignore or silently drop unknown tags — they signal a new workflow forming.

**Sync cadence:**
- **Daily:** No automated sync. Rob writes freely. Context loads naturally when a session starts via `/launch`.
- **On-demand:** Rob asks for a sync explicitly, or starts a session — agent reads HANDOFF + today's note only.
- **Sunday (weekly review):** Rob invokes `/launch` → agent detects Sunday → offers full weekly scan via `daily-reflector` skill. Covers: open tasks, open fixes, unextracted journal/dream entries, anything that became a project or got stalled. This is Rob's laundry day — designated sync day.

**Sync rule (on-demand or Sunday):** Grep the last 7 daily notes for `#task` and `#fix` without `#completed`. Log unresolved items in `[[Task Inbox]]` and surface them before proceeding.

**No automated API usage:** Do not run scripts, MCPs, or external tools unless Rob explicitly asks. Brave Search, Ollama scripts, YouTube processor, etc. — all on-demand only. Exception: Ollama local scripts Rob has deliberately set to run on a schedule (these do not use cloud API credits).

**Security research lane (on-demand):** When Rob asks for security updates/community monitoring, prioritize Citadel + Shannon posture first, then optionally research upstream/open-source updates and roll findings into onboarding docs.

---

## Tag Command Decision Tree

**Tags are commands.** Every `#tag` in a daily note or brain dump is an instruction to an AI agent. When a tag is encountered, follow this tree:

```
#fix
├── One-session fix (AI can do it now)  → execute → #fix #completed in place
└── Multi-session / multi-file          → create ticket (§ Ticket Process below)
                                          → mark original: #fix → ticket → [[TKT-YYYY-MMDD-NNN]]

#todo / #task
├── Contains "APEX |"     → Google Tasks (YukiGasai plugin)
├── Contains "Personal |" → Apple Reminders (Remindian)
└── No lane tag           → [[Task Inbox]] for triage

#journal          → extract to Journal DD Month.md; leave one stub line in brain dump
#dream-journal    → extract to Dream Journal HUB monthly section
#idea topic: desc → create [[topic]] from Brain Dump Capture template; replace with #idea-logged → [[topic]]
#question text    → create [[title]] from Brain Dump Capture template; replace with #question-logged → [[title]]
#implement        → treat as #task with project scope; route to [[AI Architecture HUB]] if AI-related
#research topic   → create Research note (§ Research Protocol below); findings become #task items
#completed        → no action needed; item is resolved
```

**Single-click board:** [[Task Management HUB]] → `## ✅ All Open Work` — Dataview of every open item across the vault.

**Completion rule (enforced):** Check the checkbox (`- [ ]` → `- [x]`) AND insert `#completed` immediately after the action tag. Never delete or rewrite the rest of the line. Example: `- [x] #fix #completed cleaned up the routing table`.

---

## Ticket Process

A `#fix` or `#task` becomes a **ticket** when it:
- Requires more than one AI session to complete, OR
- Touches multiple files or systems, OR
- Rob explicitly says "make a ticket"

**Creating a ticket:**
1. Create `6. AI/Tickets/TKT-YYYY-MMDD-NNN — short-description.md` (next sequential NNN)
2. Frontmatter: `status: open`, `tags: [ticket]`, `source: [[YYYY-MM-DD]]`
3. Body: problem statement, steps taken so far, next action, agent sign-off block
4. On the original daily line, append: `→ [[TKT-YYYY-MMDD-NNN]]`

**Completing a ticket:**
- Set `status: done` in frontmatter
- Mark `#fix #completed` (or `#task #completed`) on original daily note line
- Append ticket wikilink: `#fix #completed → [[TKT-YYYY-MMDD-NNN]]`

**Ticket index:** [[Task Inbox]] backlog table — add a row when creating, update status when closing.

---

## Research Protocol

When the `research` skill runs or any agent produces a research note, follow this so findings flow into the task system:

1. **Note frontmatter** must include: `status: complete`, `type: research`, `source_channel: research-skill`, `tags: [research]`
2. **Actionable findings** get tagged `#task` inline in the research note — tagged in place, not moved
3. **At session end:** surface those `#task` lines into [[Task Inbox]] backlog table (one row per item; note `source_research: [[Note Title]]`)
4. **Tasks spawned from research** carry `source_research: [[Research Note Title]]` in their ticket/capture note frontmatter so the chain is traceable

**Why:** Without this, research evaporates — written but never actioned. This closes the loop between "found something" and "need to do something."

---

## Agent Knowledge Map — load on demand only

| Need | Where |
|---|---|
| Models, commands, "which AI for what" | `AI.md` (stack master) |
| **Project AI chat** (handoff file for Claude Projects / isolated coding chats) | `AGENTS.md` → **Project AI chat file**; template `5. Settings/Templates/🗂️ Project AI chat.md`; repo mirror `AI-PROJECT-CHAT.md` |
| Detailed routing rules, Ollama models, failover | `AI.md` § Which AI for What + § Tool choices |
| Open Brain modular system plan (layers/modules/contributor workflow) | `1. Projects/Open Brain Master Plan.md` |
| Personal config layer, plugins, fork divergence, **upstream / attribution** | `FORK.md` (see *Upstream, credits, and open source*); stack inventory in `6. AI/My Tech Stack.md` |
| Public / GitHub-facing story and **chain of command** (Obsidian first → your yes last) | `Second Brain (pc)/README.md` (opening section) — mirrors `FORK` + `HANDOFF`/`AGENTS` order |
| APEX **H:** path hygiene, **when to grep** old `W` prefixes, `next_review` nudge | `3. Resources/APEX drive_path maintenance.md` (points at [[APEX Drive PARA Map]]); Sunday scan in `daily-reflector` skill |
| HUE repo `AI-PROJECT-CHAT.md` staging (copy to Dwight repos) | `6. AI/Repos-on-HUE/README.md` |
| Rob's preferred response formatting (paste-ready, exact values first) | `3. Resources/Rob Communication Preferences.md` |
| Rob Trusted Vault autonomy defaults (high local autonomy + security guardrails) | `3. Resources/Agent Autonomy Profile — Rob Trusted Vault.md` |
| Date-note setup (Daily/Weekly), device-by-device checklist, and future update protocol | `5. Settings/Distribution/OPEN_BRAIN_PERIODIC_NOTES_SETUP.md` |
| Private data-footprint framework (schema/process in vault, raw data outside vault) | `3. Resources/Rob Data Footprint HUB.md` + `5. Settings/Distribution/OPEN_BRAIN_PRIVATE_DATA_ADAPTER_GUIDE.md` |
| Cross-source note import pipeline (Apple Notes baseline), cleanup rules, and compounding import QA loop | `5. Settings/Distribution/OPEN_BRAIN_NOTE_IMPORT_SYSTEM.md` + run ledger `OPEN_BRAIN_NOTE_IMPORT_LOG.md` |
| Running onboarding quality log (friction -> fix -> doc update) | `5. Settings/Distribution/OPEN_BRAIN_ONBOARDING_IMPROVEMENT_LOG.md` |
| Onboarding Q&A intake + security/adoption watch | `5. Settings/Distribution/OPEN_BRAIN_ONBOARDING_QA.md` |
| Monthly onboarding security rollup (Shannon + escalation posture) | `5. Settings/Distribution/OPEN_BRAIN_MONTHLY_ONBOARDING_SECURITY_REVIEW.md` |
| Manual fallback when Shannon is required but unavailable | `5. Settings/Distribution/OPEN_BRAIN_MANUAL_SECURITY_FALLBACK_CHECKLIST.md` |
| Shannon pentest guidance (security lead workflow) | `3. Resources/AI Architecture HUB.md` (Phase 4 Shannon section) |
| Vault structure — explore live with glob/find | Don't read a stale map; run `glob` or `ls` |
| Citadel status, project velocity, phase progress | `.claude/skills/citadel/SKILL.md` |
