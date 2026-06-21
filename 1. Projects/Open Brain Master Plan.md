---
aliases:
  - "✱ Open Brain Master Plan"
cssclasses: [hide-properties]
tags: [hub, master-plan, open-brain, template, automation]
status: active
para_bucket: projects
task_scope: open-brain
task_lane: area
ace: atlas
updated: 2026-04-27
---

# Open Brain Master Plan

> [!abstract] 📍 [[🏠 Home]] · [[🏠 Home#Projects|Projects]]

System plan for building, packaging, and sharing Open Brain as a modular vault system.

## Why this exists

- Keep one source of truth for how the system is structured
- Make contributor fixes plug-and-play instead of custom rewrites
- Let builders pick modules (automation, memory, routing, dashboards) without adopting everything

## Layering model (intentional, not sync error)

### Layer 1: Vault root (`YourVault/`)

- Purpose: compatibility stubs and launcher surface for tools that open the parent workspace
- Typical files: `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `OLLAMA.md`, `HANDOFF.md`, `AI.md`, `MF-*.md`
- Rule: keep these thin; point to canonical docs in `Second Brain (pc)/`
- Human note: if you are new, ignore root stubs and start inside `Second Brain (pc)/`

### Layer 2: Canonical workspace (`Second Brain (pc)/`)

- Purpose: active source-of-truth docs, automations, and skills
- Rule: all policy/procedure edits happen here first
- Includes `.claude/`, canonical governance docs, and all working notes

### Layer 3: Knowledge architecture (`1. 🎯 Second Brain🧠/`)

- Purpose: strategy, architecture, and reusable operating knowledge
- Rule: long-term system design lives here, not in daily notes or ad hoc chat logs

## Module system (pick and choose)

Default packaging should optimize for low effort adoption:

- **Required top-level sections:** `README` + `HOWTO`
- **Nested in HOWTO (optional blocks):** `AUTOMATIONS`, `FOLLOW-UP TASKS`, `ADMIN/LOGINS`
- **Rule:** do not force all 5 blocks as peers unless a module is complex enough to justify it

### Automation maturity decision tree (Level 0-5)

Each module should declare a current automation level:

- **Level 0:** manual only (checklist and links)
- **Level 1:** assisted manual (prompt templates, command snippets)
- **Level 2:** local scripted (single script/command, human-triggered)
- **Level 3:** local agent loop (scheduled or multi-step local flow)
- **Level 4:** hybrid (local default + paid fallback when local quality fails)
- **Level 5:** full service automation (paid hosted AI/service-driven workflow with monitoring)

Decision policy:

1. Start local-first (`L0` -> `L2`) and prove reliability
2. Move to `L3` only when repeatability is stable
3. Use `L4` when local models cannot reliably meet quality/time requirements
4. Use `L5` only for high leverage tasks where paid automation clearly outperforms local options
5. Document downgrade path (how to run module if paid service is unavailable)

### Recommended module count (v2)

Use **7 modules total**:

- **4 core modules** (required for a working baseline)
- **3 optional modules** (enabled as needed)

This keeps install complexity low while preserving plug-and-play flexibility.

### Module catalog (v2)

| Module | Tier | Purpose | Primary docs | Automation hooks | Follow-up tasks |
| --- | --- | --- | --- | --- | --- |
| Core Governance | Core | Agent behavior + naming + handoff | `AGENTS.md`, `HANDOFF.md`, `AI.md` | `/launch`, handoff update flow | Confirm device routing + privacy rules |
| Local AI Runtime | Core | Local-first AI stack and routing | `AI.md`, `AI Workstation HUB.md` | `noknok`, `aider`, `robclaude` | Health checks + backup strategy |
| Mobile Intelligence | Optional | Vault context on phone via Tailscale mesh | `AI Workstation HUB.md`, `Voice-to-Obsidian App Project.md` | `sync_to_anythingllm.py`, `generate_context_bundle.py`, `/sweep` Phase 3.5 | Set `ANYTHINGLLM_API_KEY`; re-upload `mobile_context.md` weekly; voice app replaces this long-term |
| Session Intelligence | Core | Session logs, chat imports, metadata normalization | `6. AI/Claude Chats/*`, templates | `normalize_ai_sessions.py`, `organize_claude_chats.py` | Metadata audit and dashboard refresh |
| Open Brain Architecture | Core | Phase model + security baseline | `AI Architecture HUB.md`, this plan | Citadel checks, phase checklists; **Hermes Phase 3 live** (brief 7:15am, triage 7:30am, patterns 8am Sunday — see [[Hermes AI — Phase 3 Architecture]]) | Shannon gate before Phase 4 write permissions; wire OpenClaw to vault |
| Drive Bridge | Optional | Project MF sync and mirror workflow | `Drive-Obsidian Sync Protocol.md` | `push_drive_mirror.py` (cron 8:30am daily — **live 2026-05-10**) | Add `drive_path` to more hub notes; validate Windows path coverage on Dwight |
| Integrations & Admin | Optional | External logins/connectors, channel bots, and account boundaries | `AGENTS.md`, `Drive-Obsidian Sync Protocol.md`, `.claude/commands/*` | Google/Calendar/Gmail/Drive connector flows; **OpenClaw Telegram gateway** (`@ChorizoMuertebot` — live 2026-05-10, see [[open claw]]) | Wire filesystem MCP to OpenClaw workspace; Shannon gate before connecting sensitive accounts |
| Knowledge Ops | Optional | Content workflows, triage, and graph hygiene | `.claude/skills/*`, relevant hub notes | research/tasks/content-editing/metadata scripts | Weekly cleanup + tagging pass |

### Module selection profiles

- **Starter profile (recommended for most users):** Core Governance + Local AI Runtime + Session Intelligence + Open Brain Architecture
- **Operator profile:** Starter profile + Drive Bridge + Integrations & Admin
- **Builder profile:** Operator profile + Knowledge Ops
- **Lazy profile (minimum viable):** Core Governance + one module at `L0-L2` only

## Beginner quick start (under 15 minutes)

If you want value fast and do not want full setup yet:

1. Open `Second Brain (pc)/` and ignore root stubs
2. Use `Lazy profile`: `Core Governance` + `Drive Bridge`
3. Run one local action only (for example one `push_drive_mirror.py` test)
4. Log result in today's AI session note and stop there

This gives a useful outcome without paid services or deep architecture setup.

## Plain-language glossary

- **MF (Master File):** the primary version of a note/process
- **Canonical:** the main copy you should edit
- **Stub:** a pointer file that redirects tools to the canonical file
- **Module:** one installable part of Open Brain (governance, drive sync, sessions, etc.)
- **Automation level 0-5:** how automated the module is (0 = manual, 5 = fully automated paid flow)

## Contributor workflow (living docs)

When someone improves part of the system:

1. Update the canonical doc in `Second Brain (pc)/`
2. Update this master plan if structure/modules changed
3. Update `FORK.md` if change is template-worthy
4. Log work in today's AI session note
5. Push changes so Open Brain consumers can pull updates

## Naming convention policy

- Default naming language: **MF (Master File)**
- Allowed `MD` only for:
  - medical context
  - compatibility metadata (`md_role`)
  - historical quote preservation
  - markdown technical references (`.md`)
  - external IDs/acronyms not tied to naming convention

Reference: [[MF Naming Exceptions Ledger]]

## Packaging roadmap for builders

- [x] Publish module matrix table as reusable onboarding card
- [x] Add per-module README/HOWTO notes with standard template
- [x] Publish first 3 starter module packs (`Core Governance`, `Session Intelligence`, `Drive Bridge`) in `5. Settings/Templates/Open Brain Modules/`
- [x] Add automation maturity decision tree (`L0-L5`) with local-first and paid fallback policy
- [x] Add one-click starter distribution pipeline (`5. Settings/Distribution/`) with manifest-based export + setup script
- [x] Add a running onboarding improvement log (`5. Settings/Distribution/OPEN_BRAIN_ONBOARDING_IMPROVEMENT_LOG.md`) so each setup run improves docs/scripts
- [x] Add onboarding Q&A intake + security/adoption signal capture (`5. Settings/Distribution/OPEN_BRAIN_ONBOARDING_QA.md`)
- [x] Add monthly onboarding security review process (`5. Settings/Distribution/OPEN_BRAIN_MONTHLY_ONBOARDING_SECURITY_REVIEW.md`)
- [ ] **Plugin setup screenshot guide** — capture screenshots for each critical toggle in the plugin guide (`OPEN_BRAIN_PLUGIN_GUIDE.md`): Templater folder template rule, Core Daily OFF toggle, Periodic Notes exact fields. Rob takes or Claude collects. Embed in `OPEN_BRAIN_PLUGIN_GUIDE.md` under each plugin section. → See `5. Settings/Distribution/OPEN_BRAIN_PLUGIN_GUIDE.md` § improvement backlog.
- [ ] Add “admin prerequisites” checklist for accounts/integrations
- [ ] Add “first 7 days” onboarding runbook for new users
- [ ] **Second Brain — Minimal lane:** separate manifest (or profile flag) for “structure + templates only” — optional `.claude/` / automation off; daily/Periodic defaults documented for no-automation installs (may reference archived vault snapshots for parity).
- [ ] **Open Brain “umbrella” link:** decide what the public Open Brain project **points to** long-term (community hub, security newsletter, template index — TBD) without breaking the repo-as-source-of-truth rule.

## Distribution story (Second Brain vs Open Brain)

**Second Brain** is the user-facing idea: a personal Obsidian workspace people grow over time.

**Open Brain** is how you **ship** that idea safely on GitHub: manifests, setup scripts, onboarding evidence, security reviews (Shannon / Citadel / monthly rollup), and optional automation. Friends can “one-click” the **starter zip**; power users may clone — both are still a **Second Brain** once opened in Obsidian.

**Lanes (see `Second Brain (pc)/README.md`):**

1. **Minimal** — no-strings note-taking; lighter or zero automation (roadmap).
2. **Starter (Open Brain zip)** — current `build-open-brain-starter.ps1` + `starter_manifest.json` path; primary friend test channel.
3. **Full clone** — maintainer / trusted dev only; never confuse with the giftable zip.

**Functional + safe before scale:** each real onboarding run fills `OPEN_BRAIN_ONBOARDING_IMPROVEMENT_LOG.md` + `OPEN_BRAIN_ONBOARDING_QA.md`; security-sensitive packaging changes follow Citadel-first + Shannon (or manual fallback) per `AGENTS.md`.

## Rob — Obsidian periodic cadence (integration master plan)

**Goal:** one predictable rhythm—**dailies** for execution, **one weekly home** (no two competing “weekly diaries”), **longer** periods when you are ready.

| Cadence | Periodic Notes plugin (toggle) | Phase | Notes |
|--------|----------------------------------|-------|--------|
| **Daily** | **Periodic — Daily** (Core Daily OFF) | **1 — on now** | `YYYY-MM-DD` in `0. Daily`, sort **Z→A** on this folder. Keep one controller only: Periodic Daily ON + Core Daily OFF. See [[5. Settings/Daily Nav Options]]. |
| **Weekly** | **Periodic — Weekly** | **1 — on now** | **One story:** the Sunday `weekly_review.py` + `daily-reflector` run still writes the narrative scan to **`1. 🎯 Second Brain🧠/Weekly Review YYYY-MM-DD`** (or equivalent). The **Periodic weekly** file is the **hub**: open it from the calendar, keep it *short* at the top (links to the latest `[[Weekly Review ...]]` + last 7 dailies, or a one-line “see this week’s review”). **Do not** run two long parallel weeklies. |
| **Monthly** | **Periodic — Monthly** | **2 — later** | Turn on when you want a “month in review” habit; not required for current automation. |
| **Quarterly** | **Periodic — Quarterly** | **2 — later** | Your **APEX** `next_review` in [[APEX drive_path maintenance]] is separate; add this note when you want a *global* quarter review, not to duplicate that. |
| **Yearly** | **Periodic — Yearly** | **2 — later** | Optional annual review. Enable when you will actually open the file. |

**Migrate (Periodic):** one-time, so Periodic **folder + date formats** match **core Daily notes** and do not fight the vault `.json` settings.

**Implementation guide (single source):** `5. Settings/Distribution/OPEN_BRAIN_PERIODIC_NOTES_SETUP.md` — exact values, per-device checklist, and update protocol for this cadence.

**Template pointers:** `5. Settings/Templates/` — add or adjust weekly MOC when you turn Periodic weekly on, so the hub stays thin.

## Rob — Private data footprint (don’t forget to implement)

**Goal:** keep **schemas + process** in the vault, keep **raw personal data** in a private local store (SQLite + JSON snapshots), then publish **aggregate-only** summaries when you choose.

**Hub + docs:** [[Rob Data Footprint HUB]] — ingestion, schema, and adapter guide live there; do not let this drift to “only in chat.”

**When you’re ready to go beyond the pilot, do this in order:**

1. **Real data, not seed placeholders** — put your YouTube (or other) export under `<PRIVATE_DATA_ROOT>/raw_exports/youtube/`, fill a normalized snapshot (see `5. Settings/Distribution/youtube-manual-import-template.json`), re-run `load-footprint-snapshot.ps1` → `generate-footprint-report.ps1`.
2. **Optional next automation** — add a small parser for *your* export file shape so you are not hand-editing JSON every time (still local, still private).
3. **Backup the private root** — include `<PRIVATE_DATA_ROOT>` in your personal backup/retention; it is intentionally outside Obsidian.
4. **Vault “publish” is manual and aggregate-only** — copy only high-level bullets from `reports/footprint-report-*.md` into a short vault note if you want it in Open Brain; never paste full raw exports.
5. **Security lane unchanged** — connector or pipeline changes stay **Citadel-first**; **Shannon** (or the documented manual fallback) when policy says so.

**Paste-ready private root (this PC pilot):** `C:\Users\<YOUR_WINDOWS_USER>\RobDataCenter\` (adjust if you move to `D:\` or NAS later).

## Related

- [[Rob Data Footprint HUB]] — private footprint pipeline (vault = structure; data = local)
- [[AI Architecture HUB]]
- [[AI]]
- [[FORK]]
- [[Drive-Obsidian Sync Protocol]]
- [[MF Naming Exceptions Ledger]]
- [[5. Settings/Templates/Open Brain Modules/Module Template]]
- [[5. Settings/Daily Nav Options]] — dailies format + file sort

## Query/View Spec (Open Brain lane)

Open Brain task views must surface the same open work as Second Brain when notes are marked with shared task metadata.

### Required task metadata

- `status`: `open` or `active`
- `para_bucket`: `projects` or `areas`
- `task_scope`: `open-brain` or `both`
- `task_lane`: `project` or `area`

### Open Brain views

- **Open Brain — Projects queue**
  - Filter: `task_scope in [open-brain, both]` + `task_lane = project` + `status in [open, active]`
- **Open Brain — Areas queue**
  - Filter: `task_scope in [open-brain, both]` + `task_lane = area` + `status in [open, active]`

### Mapping rule

If a todo should appear in both systems, set:

- `task_scope: both`
- `task_lane: project` or `area` as appropriate

This keeps Open Brain and Second Brain views synchronized without duplicating task notes.
