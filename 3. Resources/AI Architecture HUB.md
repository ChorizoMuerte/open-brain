---
aliases:
  - "✱ AI Architecture HUB"
cssclasses: [hide-properties]
tags: [hub, moc]
status: active
para_bucket: resources
task_scope: both
task_lane: area
ace: atlas
updated: 2026-04-27
---

# AI Architecture HUB

> [!abstract] 📍 [[🏠 Home]] · [[🏠 Home#Resources|Resources]]

#hub
Hub: [[ Home]]
Related: [[anthropic gave ai agents open claw power]], [[day 5 of open claw]], [[Unified AI Gateway]], [[AI Decision Tree]], [[Raspberry Pi  AI data manager vision]]

> [!abstract] Route → [[HANDOFF|Session]] · [[3. Resources/AI|AI Stack]] · [[AGENTS]] · [[Task Management HUB|Todos]] · Citadel → `/skills/citadel`

---

A personal AI agent system built on top of Second Brain  proactive, local-first, and security-hardened. Unlike OpenClaw/Moltbot (which gave broad permissions to an untrusted framework), this is built incrementally with each layer reviewed before the next is added.

## Naming Convention (MF standard)

- Naming source of truth: [[AI]]
- Use **MF (Master File)** for governance and AI-stack language
- Keep `MD` only for medical references, legacy compatibility redirects/metadata, or archived quotes

## Master Plan Link

- System master plan (modular build + contributor workflow): [[Open Brain Master Plan]]

---

## The Three Pillars

From [[anthropic gave ai agents open claw power]]  an agent needs all three to be useful:

| Pillar | What it means | Status |
|--------|--------------|--------|
| **Memory** | Reads and writes to a persistent DB  remembers past interactions, patterns, decisions | Phase 2 |
| **Proactivity** | Acts without a prompt  wakes on schedule, monitors feeds, triggers on events | Phase 3 |
| **Tools** | Calls APIs, reads files, generates artifacts, takes real-world actions | Phase 1 |

---

## Security Foundation  Lessons from OpenClaw

From [[day 5 of open claw]]  what NOT to build:

| OpenClaw failure | How we avoid it |
|-----------------|-----------------|
| Localhost trusted all connections  exposed to LAN/proxy traffic | Bind only to 127.0.0.1, never 0.0.0.0 for agent endpoints |
| One malicious email + prompt injection = full system access in 5 min | Never give agent shell exec or credential access by default  add permissions per tool, one at a time |
| ClaudeHub marketplace had zero moderation  supply chain risk | No third-party skill marketplaces  all tools written locally or from audited sources |
| Broad permissions from day one  "hands and feet" before trust is established | Minimal permissions first, expand only after each tool is validated |
| Users connected live financial/health/client data immediately | Sandbox with non-sensitive data first; gate sensitive access behind explicit approval |

**Core rule:** Useful agents need broad permissions. Grant permissions incrementally, not upfront.

### Gemini Review Findings (2026-03-22)

| Gap | Risk | Fix |
|---|---|---|
| **No pre-execution snapshots** | Proactive loop modifies 50 files with no undo | Git commit or snapshot before any Phase 3/4 agent run |
| **Prompt injection via content** | Agent reads malicious web page/email, executes hidden instructions | **Review Buffer**: proactive agents write to `0.  Inbox/Agent_Drafts.md` for manual approval before touching Second Brain |
| **NPM supply chain** | MCP wrapper update could introduce exfiltration | Pin all MCP package versions; prefer custom Python/Bash wrappers for critical local tools |
| **Dual-sync (iCloud + Syncthing)** | iCloud evicts files, creates `(1)` duplicates, Syncthing propagates the mess | **Migrate vault OFF iCloud**  use Syncthing as sole sync, Möbius for iOS |

---

## Architecture  Existing Infrastructure

Already in place (no new setup needed):

- **Ollama on mobile / edge node** (Tailscale IP: `<TAILSCALE_IP_MOBILE>`  **fill locally**)  private LLM inference, zero cloud exposure
- **Ollama on Gaming PC**  heavy inference via Tailscale mesh
- **Tailscale mesh**  secure tunnel between all devices
- **LiteLLM Gateway**  unified proxy, planned in [[Unified AI Gateway]]
- **Claude Code**  multi-file vault operations, tool chains
- **Cron automation**  already running (daily astrology script as proof of concept)

---

## Build Phases

### Phase 1  Tools (Local, Read-Only First)
Get MCP servers working. Start with read-only tools, no execution.

- [x] **Obsidian Local REST API**  plugin installed (v3.5.0), API key configured, REST API works via curl. MCP npm wrapper (v1.1.0) has endpoint mismatch  use direct API or wait for package update
- [x] **Filesystem MCP**  Claude can read/write vault directory (scoped to your vault root only, @modelcontextprotocol/server-filesystem)
- [x] **Syncthing**  Mac  PC vault sync over Tailscale mesh (both auto-start on boot)
- [x] **SSH to PC**  Remote command execution via `ssh <YOUR_USER>@<TAILSCALE_IP_HOME>` (Tailscale)  **redacted in public template**
- [x] **Daily Astrology on PC**  Python 3.12 + kerykeion installed, Task Scheduler at 7 AM
- [x] **OpenClaw reinstalled (2026-05-10)** — v2026.5.7, `npm install -g openclaw@latest` (Node 22 LTS). Gateway running on Mac loopback only. Telegram channel live (`@ChorizoMuertebot`), owner set, pairing approved. ClaudeHub disabled. See [[open claw]] for full config + next steps.
- [x] Test: Claude can read/search/write vault files directly (file access + curl to REST API)

### Phase 2  Memory (Persistent Context)
Add a layer that persists between conversations.

- [x] **Memory Graph MCP**  knowledge graph of facts about the owner, projects, relationships (installed 2026-04-19, `@modelcontextprotocol/server-memory` v2026.1.26 via npx)
- [x] **SQLite MCP**  queryable log of decisions, patterns, health data, transit readings (installed 2026-04-19, `mcp-server-sqlite` v2025.4.25, DB at `C:\Users\<YOUR_WINDOWS_USER>\AppData\Local\open-brain\memory.db`)
- [x] Define what gets stored: decisions, body check entries, project status, weekly patterns — see `Phase 2 — Memory MCP Setup.md` storage policy
- [x] Privacy gate: memory DB stays on local machine only (no cloud sync) — verified 2026-05-06: `memory.db` at `AppData\Local\open-brain\` and `footprint.db` at `RobDataCenter\db\` both outside Syncthing + iCloud scope

### Phase 3  Proactivity (Scheduled Loops)
Agent wakes up on schedule and acts without prompting.

- [x] **Brave Search MCP**  safe external search (no auth token exposure) — connected with active key, verified in `claude mcp list`
- [x] Daily morning brief: pull weather, calendar, transit reading, key tasks  append to daily note — **live** via `hermes_brief.py` cron 7:15am (since 2026-05-08); skill at `.claude/skills/hermes/brief/SKILL.md`
- [ ] Weekly pattern report: query memory DB, surface correlations (sleep/pain/energy) — skill written at `.claude/skills/hermes/patterns/SKILL.md`; not yet scheduled
- [ ] Task triage loop: scan recent daily notes for unprocessed #task/#fix/#todo items — skill written at `.claude/skills/hermes/triage/SKILL.md`; not yet wired to /sweep
- [ ] Content calendar: scan scheduled posts, suggest updates based on current events

### Phase 4  Execution (Gated, Explicit)
Only after Phases 13 are stable and trusted.

- [x] Google Calendar  connected (read/write via Circleback plugin, as of 2026-03-21)
- [x] Gmail  connected (read/draft via Circleback plugin, as of 2026-03-21)
- [x] Google Drive  connected (read/search via Circleback plugin, as of 2026-03-21)
- [ ] Each new execution permission requires a deliberate decision and note here
- **Note:** These arrived via Circleback before the security phases were fully established. Use with explicit approval per action only  no automated loops on email/calendar yet
- [ ] **Shannon v1.2.0** ([KeygraphHQ/shannon](https://github.com/KeygraphHQ/shannon)) — autonomous AI pentester for web apps/APIs. Classified here because it actively exploits targets. Dev server scan plan in `[[Dev Server Security + Shannon Plan]]`. Gate: **Shannon clears voice app before any Phase 3 loops run**.
  - **Engine:** Claude API — **not Ollama** (issue [#260](https://github.com/KeygraphHQ/shannon/issues/260): Qwen causes `OutputValidationError` retry loops that hang 75+ min)
  - **First-run:** Use `--debug` flag to surface worker logs — guards against issue [#303](https://github.com/KeygraphHQ/shannon/issues/303) (fresh-install workflow timeout)
  - **Reports:** Watch for issue [#300](https://github.com/KeygraphHQ/shannon/issues/300) — file write fails on oversized reports; run single endpoint first
  - **Worker image:** ~1GB pull via `docker-pull-helper.ps1` on Dwight — needs one desktop session, then all future runs are SSH-executable
  - **Ollama-as-target is fine** — just not Ollama-as-engine

---

## MCP Server Roadmap

Priority order  local-first, read before write, no cloud before trust is established:

| Server | Type | Priority | Risk level | Status |
|--------|------|----------|------------|--------|
| Obsidian Local REST API | Local | First | Low  read-only vault search | ️ Connected but MCP package v1.1.0 incompatible with plugin v3.5.0  API works via curl |
| Filesystem MCP | Local | First | Medium  scope to vault only |  Installed, scoped to vault |
| Memory Graph MCP | Local | Second | Low  local knowledge graph |  Installed 2026-04-19 (npx `@modelcontextprotocol/server-memory`) |
| SQLite MCP | Local | Second | Low  local DB |  Installed 2026-04-19 (Python `mcp-server-sqlite`, DB outside vault) |
| Brave Search | External | Third | Low  no personal data | Not installed |
| Google Calendar | External | Fourth | Medium  real calendar actions |  Connected via Circleback plugin |
| Gmail | External | Fourth | High  gate carefully |  Connected via Circleback plugin |
| Google Drive | External | Fourth | Medium  read access |  Connected via Circleback plugin |

---

## MCP Project Kickoff (active now)

Goal: move MCP work from "installed" to "reliable daily use" without breaking privacy gates.

### Sprint 1 (this week)

- [x] Finalize Phase 2 storage policy in writing (what is allowed in SQLite vs Memory Graph vs vault notes) — see `Phase 2 — Memory MCP Setup.md` (`Storage policy v1`)
- [x] Seed `decisions` table with first 10 real entries from recent AI sessions
- [x] Add one repeatable query for weekly pattern review and save it as a reusable snippet
- [x] Install and test **Brave Search MCP** as Phase 3 starter (read-only search flow first) — connected with active key and verified in `claude mcp list`
- [x] Run one end-to-end "morning brief" dry run manually (no schedule yet)

### Exit criteria

- [x] At least one MCP query is used in normal daily workflow (weekly decision-count query used in morning-brief dry run)
- [x] Privacy gate for memory data is documented and verified local-only
- [x] One short "how to recover" note exists for MCP failures (restart + quick checks) — `MCP Recovery Quick Checks.md`

### Deferred track (after current project wraps)

- [ ] Evaluate grandma computer OS options (`Qubes OS` vs simpler alternatives like Linux Mint / ChromeOS Flex) and decide based on usability + maintenance burden

---

## Privacy Routing (enforced)

| Content type | Allowed |
|---|---|
| Memory DB reads/writes | Ollama (any local device — Mac, Dwight, S20, iPhone) |
| Journal / daily notes | Ollama (any local device) — never cloud |
| Health, body check, pain | Ollama (any local device) — never cloud |
| Vault structure operations | Claude Code only |
| Public research, web search | Any tool |
| Calendar / email | Claude Code + explicit approval per action |

---

## Compound Loops  Long-Term Vision

From the video ([[anthropic gave ai agents open claw power]]):
> The true value lies in the agent compounding work over many cycles  running hundreds of experiments, improving automations, building on its own output.

Future loops to build toward:
- **Weekly self-review**: query pain journal, body check, energy logs  surface what's working
- **Project velocity**: check Citadel progress, flag stalled threads, suggest next actions
- **Astrology depth**: as [[ Astrology HUB]] Learning Queue fills in, readings get richer automatically
- **Knowledge synthesis**: identify unlinked notes with common themes, suggest connections

---

## Cross-Platform Status (as of 2026-03-22)

| Component | Mac | PC | S20 |
|---|---|---|---|
| Claude Code |  |  |  |
| Gemini CLI |  |  |  |
| Ollama |  |  |  |
| Syncthing |  auto-start |  auto-start | planned |
| Vault sync |  Syncthing only (~/Documents/Obsidian/) |  Syncthing only (Documents\Obsidian\) |  |
| Astrology script |  cron 7 AM |  Task Scheduler 7 AM |  |
| Tailscale |  `<TAILSCALE_IP_MAC>` |  `<TAILSCALE_IP_HOME>` |  `<TAILSCALE_IP_MOBILE>` |
| Python 3.12 |  |  |  |

**Next for mobile**: Möbius Sync (iOS Syncthing client, $5.99) for offline vault on iPhone/iPad

---

## Setup Guides

- [[1Password CLI Setup (Windows)]]  `op` install + the `op signin` step the docs skip; Windows Hello after first auth

---

## Active Notes

- [[anthropic gave ai agents open claw power]]  YouTube notes: Memory + Proactivity + Tools framework
- [[day 5 of open claw]]  Security postmortem on Moltbot/OpenClaw
- [[open claw]]  OpenClaw overview + UpWork sub-agent idea
- [[Unified AI Gateway]]  LiteLLM proxy config for mesh routing
- [[AI Decision Tree]]  routing rules for all AI tools
- [[Cyber security and AI — research reference list]]  people/channels to prioritize for security + AI research

