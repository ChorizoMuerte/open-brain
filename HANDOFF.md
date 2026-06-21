---
title: "MF — HANDOFF (session master)"
mf_role: session-master
md_role: session-master
md_summary: "Live runway for the current task; expires when you update it."
handoff_stamp: 2026-06-04-vault-standardization-c2
---

# HANDOFF — Active Agent Context

> **Single entry point for any AI agent** (Claude, Cursor, Gemini, Ollama, Copilot).  
> **MF role:** Session master — read **first**, then `AGENTS.md` → `AI.md` → tool-specific doc (`CLAUDE` / `GEMINI` / `OLLAMA`).  
> **Repo root:** Workspace may be `YourVault/` — stub `HANDOFF.md` there points here. **Edit this canonical file** (below); optionally mirror one line to the root stub if you use the parent folder as workspace.  
> When you finish substantive work, update the **Active Handoff** block below
> AND mirror a one-line bullet to today's daily note `> [!tip]` Current Focus.

> [!abstract] Route → [[AGENTS|Rules]] · [[3. Resources/AI|AI Stack]] · [[CLAUDE]] · [[GEMINI]] · [[Task Management HUB|Todos]] · [[IT Ticket Queue|Tickets]]

## Give vault access — read this chain only

**Paste / attach first:** `HANDOFF.md` (this file).  
**Then in order:** `AGENTS.md` → `3. Resources/AI.md` → your tool file (`CLAUDE.md` / `GEMINI.md` / `OLLAMA.md`).  
**If creating or renaming notes:** `3. Resources/Vault Naming & Change Registry.md`.  
**If coding a named project:** that project's `… — Project AI chat.md` (and repo `AI-PROJECT-CHAT.md` if it exists).

**Not agent rules** (common confusion — do not treat as instructions):

| Path | What it actually is |
|------|---------------------|
| `6. AI/Claude Chats/claude.md` | Dataview **index** of exported chats |
| `3. Resources/Claude.md` | Resource hub about Claude tooling |
| Any random note in `1. 🎯 Second Brain🧠/` (e.g. research zettels) | Vault content — read only when the task needs it |
| `6. AI/Claude Chats/YYYY-MM-DD — AI Session.md` | Session **log** — append only, not startup context |

---

## Active Handoff

- **Last updated:** 2026-06-13 (Claude — APEX/meetings reorg)
- **Left by:** Claude
- **Newest:** 🟢 **APEX + meetings reorg (2026-06-13, Claude → [[TKT-2026-0613-001 — APEX + meetings reorg|TKT-2026-0613-001]])** — `1. Projects/` was 198 flat notes. Created `1. Projects/APEX/` with per-project subfolders (Speed AR, Camp, Security, TV, APEXbot, Denver Ops; APEX HUB at root); moved ~30 APEX notes in. Created `2. Areas/Meetings/`; moved 11 meetings (`para_bucket`→areas, nav→Areas/[[Meetings HUB]], `Related:` set; jill→Health, Uspk→Parkour, rest→APEX). Bidirectional `## Meetings` backlinks in [[APEX HUB]]/[[My Health HUB]]/[[Parkour Events hub]] + new [[Meetings HUB]]. Projects root 198→157. `Joe apex` left in place (back-health). **Denver Ops** holds gym-ops captures (kept in Projects this pass; future: promote pure-ops to Areas). **Still open this session:** GitHub scrubbed Open Brain Starter build/push (`starter_manifest.json` fixed to new PARA layout, not yet built/pushed); Mac SSH now authorized (`robschihl@100.126.99.55`) for Mac-side Red Line work. 🟢 **Launch + Apple Notes cleanup (2026-06-13, Claude)** — `/launch` on HUE (Opus 4.8, mesh HUE up / S20 down). Found both Ollama-systems-check scripts **stale post-PARA-migration** (hardcoded deleted `0. Daily` / `00. Inbox` / `1. 🎯 Second Brain🧠`). Rob: skip YouTube, run cleanup incl. raw `4. Archive`. Fixed `cleanup_second_brain.py` (vault-wide `rglob`, `--dry-run`, `SKIP_DIRS`, decode guard; `is_imported_note` gate unchanged) → **cleaned 990 / 2,980** imported notes (`￼`, `✱ Home | … ← Back • Next →` boilerplate, dup H1, whitespace). Verified gate spared non-imported files (`￼` 441→32). **Also fixed `youtube_processor.py`** (paths → `0. Inbox` / `3. Resources/`, `DATE_RE` skips 525 historical dailies, deduped) — ran clean, created 1 stub note. **Checks:** dashboard `:3002` HTTP 200 (SPA — render needs browser; port-spec `:3001` vs `:3002` is a doc mismatch); PC legacy archive zip confirmed (3.0 GB) — **Mac legacy vault still needs archiving from the Mac**. 🟢 **Homelab hub + Atlas official (2026-06-13, Cursor)** — Hub reordered: **Start Here** = Second Brain (`:3002`) + Atlas/Odysseus (`:7000`, `APP_BIND=0.0.0.0` for Tailscale). Back Pain sidebar link fixed (`:3000` → `:3001`). Voice App + Movement Map containers restarted (were stopped 4 weeks). V2 vault paths verified on SBD, back-pain-dashboard, Atlas sync. Atlas stays port **7000** (not nginx slug — absolute `/static/` paths). **Open:** port spec mismatch (SBD spec `:3001` vs live `:3002`); voice/map need restart policy; run `sync_vault_to_atlas.ps1` when vault changes. 🟢 **Launch / Fable fix (2026-06-13, Cursor)** — `claude-fable-5` suspended globally 2026-06-12 (US export-control directive). HUE `C:\Users\<YOUR_WINDOWS_USER>\.claude\settings.json` default → **`claude-opus-4-8`** (verified). Vault `.claude/settings.json` health_hook path → V2 (was legacy `Second Brain (pc)`). `AI.md` + `launch.md` updated (Fable warning, daily path `0. Inbox`). **Action:** exit the stuck `launch` terminal and run `launch` again — existing session still has Fable loaded. `second-brain-dashboard` `DAILY_DIR` was `3. Daily` (wrong) → `0. Inbox`; `SESSIONS_DIR` → `6. AI/Claude Chats`; `back-pain-dashboard` `.env.local` still pointed at legacy `Second Brain (pc)` + protocol paths under deleted `1. 🎯 Second Brain🧠/` → `2. Areas/…`; zombie on `:3001` killed, both dashboards rebuilt + restarted (**:3001** Back Pain ✅ · **:3002** Second Brain ✅). Task Management HUB Dataview `FROM` clauses updated to new PARA folders. AGENTS/CLAUDE/skills/GEMINI daily-path refs → `0. Inbox`. Atlas `RAG_SKIP_DIRS` already correct (`0. Inbox`). **Still open:** `00. Inbox` legacy capture notes mixed with dailies in `0. Inbox` (525 dailies + misc); Mac legacy vault archive; ASR iPhone retest (`sniff1`). 🟢 **V2 vault PARA restructure (2026-06-12)** — Folders reorganized into `0. Inbox / 1. Projects / 2. Areas / 3. Resources / 4. Archive / 5. Settings / 6. AI`. All 525 daily notes moved from `0. Daily` → `0. Inbox`. Root cleaned up: only `AGENTS.md`, `HANDOFF.md`, `CLAUDE.md`, `README.md` remain at root; other agent/config files in `6. AI`. Atlas sync script updated (`RAG_SKIP_DIRS` now `"0. Inbox"`). Daily note template and today's 2026-06-12 note have correct nav-bar wikilinks. Pre-restructure backup at `H:\My Drive\Personal\4. P Archive\Second Brain Legacy Vaults\SecondBrain-V2-pre-restructure-2026-06-12.zip`. 🟢 **APEX Speed AR — mobile import fixed + Phase 2 actually live (2026-06-12)** — Rob's phone couldn't import GLB because the file picker's `accept` lacked MIME types (Android grays out `.glb`); fixed, plus import errors now list received filenames. **Deploy-path discovery:** Caddy routes `/asr` to the **creator-hub stack** (`projects\creator-hub\nginx\asr` bind mount + `asr-server` container) — the `docker\asr-app` compose stack is an **orphan nothing routes to**, so the 06-10 Phase 2 "deploy" never went live. Redeployed both pieces to the real path; health + mesh endpoints verified. Correct deploy commands now in [[APEX Speed AR — Project AI chat]]. **3rd pass:** Rob's screenshots showed iPhone + Scaniverse — phone failure = stale cached bundle and/or picking the USDZ share copy. Live build is now **`2026-06-12-sniff1`** (GLB detected by magic bytes even if renamed/extension-less; `.usdz` gets a targeted "Export Model → GLB" message; build tag shows in app header top-left). **Rob's retest steps:** close the /asr/ Safari tab fully → reopen → header must say `sniff1` → import `CPR c1.glb` via Files/Drive picker. **Gemini cross-check (Flash; Pro quota out) caught 2 real bugs, both fixed+verified:** live nginx 512k body limit would have 413'd every mesh upload (→ `260m` in `/asr/api/` location, nginx recreated) + path traversal via raw `:id` (→ `app.param` regex guard). Drive file `ASR Open Project/Course files/CPR c1.glb` is valid — Rob to retest import on phone. Uncommitted: `dev\asr-app` (Phase 2 + fixes) and `projects\creator-hub` (nginx.conf, asr-server). 🟢 **V2 → Atlas/Odysseus integration LIVE (2026-06-12)** — vault notes now in Odysseus chat RAG: **6,269 chunks** from 1,760 non-sensitive notes in ChromaDB (`odysseus_rag_custom` nomic-embed + fastembed lanes, owner `schihlrob@gmail.com`); keyword index 0 → 3,521 docs; `/api/vault` mirror refreshed to 2,975 notes. Privacy enforced at copy time: `0. Inbox/`, `5. Settings/`, journal/health/therapy/dream/finance tags all excluded from RAG (1,215 notes held back) because RAG context can reach cloud models. **Re-sync any time:** `C:\Users\<YOUR_WINDOWS_USER>\projects\atlas\scripts\sync_vault_to_atlas.ps1` (dedupes; takes ~minutes). 🟢 **Games Arcade (2026-06-12)** — pinball fixed at the physics level (flipper hitboxes never rotated; touch LAUNCH never released; lane had no exit); best-score/progress persistence in pinball/bejeweled/mastermind/arrow-maze; **repo moved to `C:\Users\<YOUR_WINDOWS_USER>\projects\games-arcade`**; all 7 routes live. Backlog → [[Games Arcade — Project AI chat]] § Paste zone. Rob to phone-test pinball.
- **Status:** 🟢 **V2 is the active vault** (`H:\My Drive\Personal\2. P Areas\Second Brain V2\`). 🟢 **Launch fixed HUE (2026-06-11)** — PowerShell profile `$VAULT` → V2 AND `~\.claude\commands`+`skills` junctions re-pointed from legacy vault to V2 `.claude`. 🟢 **Launch fixed Mac (2026-06-12)** — `~/.zshrc` `launch`/`launch-opus`/`launch-api`/`noknok` were still `cd`ing to retired `Second Brain (macbook)` while `~/.claude` symlinks already pointed at V2 (same root cause as HUE: `/launch` loaded V2 rules but cwd + file I/O hit legacy vault → API burn). Now all Mac launchers use `$VAULT_V2`; `launch`/`launch-opus` also unset `ANTHROPIC_AUTH_TOKEN`. 🟢 **Master Dashboard `:3002` on V2** — `.env.local` `VAULT_PATH` → V2; new "📂 pulling from <vault>" label under top-left brand; Current Focus + Brain Dump verified populating. 🟢 **PC legacy vault archived** — `SecondBrain-pc-RobsVault-FULL-2026-06-11.zip` (3.03 GB, 28,010 entries, verified) in `H:\My Drive\Personal\4. P Archive\Second Brain Legacy Vaults\`; originals kept until Rob OKs deletion; 🟡 **Mac legacy vault still needs archiving from the Mac**; iCloud stub vault is empty (nothing to save). 🟢 **HUE Atlas/Odysseus healthy (2026-06-11)** — login verified `:7000`; embedding lanes fixed (`EMBEDDING_URL` → `host.docker.internal:11434`, `nomic-embed-text`; `FASTEMBED_CACHE_PATH` empty-string bug); VectorRAG + MemoryVectorStore + ToolIndex ✅; Browser MCP (29 tools) ✅ — after any container **recreate**, re-run `docker exec -u odysseus atlas-odysseus-1 npx -y @playwright/mcp@latest --version` + restart. 🟢 **Mac setup (2026-06-11)** — atlas + hue-app synced; Atlas `:7000`; hue-app `:5174`; ChromaDB Mac ingest ✅ (1,251 notes). 🟡 **Atlas vault mount on Mac** — local workspace path (GDrive colon breaks Docker). 🟢 **Opus 4.8 default on HUE** (Fable suspended 2026-06-12). 🟢 **Senior Tech Coach** — admin forms shipped. 🟢 **Mom vault** — hubs rewritten.

- **Today's daily note:** [[2026-06-13]]
- **Today's AI session:** [[2026-06-13 — AI Session]]

### Red Line (must-advance)

1. **Fix Mac /launch + Ollama routing** — edit `.claude/commands/launch.md` (platform-aware path, Tailscale ping step, Mac-aware Step 2 + 4.5) and `.claude/skills/ollama/SKILL.md` (Mac → HUE API / SSH routing); full spec in `~/.claude/plans/ok-this-is-wrong-goofy-harbor.md`
2. **Legacy vault retirement** — verify PC archive zip in `4. P Archive\Second Brain Legacy Vaults\`, then archive the **Mac** legacy vault from the Mac; after Rob verifies both, delete originals
3. **Mac Atlas + HUE-app** — verify login at `http://127.0.0.1:7000` on **Mac** (HUE ✅ 2026-06-11); hue-app at `:5174`; apply HUE embedding `.env` fixes to Mac compose stack
4. **V2 Phase 1** — open Google Drive V2 vault in Obsidian (canonical), verify plugins, delete Welcome.md → [[Second Brain V2 — Plugin Setup & Migration Checklist]]

### Tangent parking lot

| Item | Status |
|------|--------|
| Google Drive PARA audit vs vault | capture only — [[APEX Drive PARA Map]] |
| HUE Gmail MCP copy | ✅ keys + mcp.json + `credentials.json` on HUE |
| Circleback MCP re-auth in Cursor | park — optional; direct Gmail is primary |
| PowerShell profile `$VAULT` → V2 | ✅ 2026-06-11 — profile + `~\.claude` junctions both repointed |
| APEX Camp curriculum | ✅ **Live** [http://100.90.101.25/camp/](http://100.90.101.25/camp/) — v0.7 board + Drive markdown masters; next: paste week into `APEX Camp week.gsheet` → [[APEX Camp Curriculum HUB]] |

### When on Dwight (HUE) — do this if you forgot why you're here

> [!important] P3b — copy repo AI-PROJECT-CHAT files (after sync)
> 1. Open Obsidian on HUE → confirm folder exists: `6. AI\Repos-on-HUE\`
> 2. Open [[6. AI/Repos-on-HUE/README]] → run the **Paste-ready (HUE PowerShell)** block (stops if folder missing).
> 3. **creator-hub:** `git pull` in `C:\Users\<YOUR_WINDOWS_USER>\projects\creator-hub` (file is on Mac repo, not vault staging).
> 4. **back-pain-dashboard:** skip if project folder missing on HUE until repo exists.
> 5. Check `- [ ]` on daily [[2026-06-04]] Todo → mark `#task #completed` when done.

**Context:** [[Vault Standardization Project]] finished C0–C3 on Mac 2026-06-04 (agent entry = `HANDOFF.md`, naming registry, project chats, staged mirrors). This copy step syncs handoff files into live code repos on HUE.

### Parked work index (detail in project chats — not duplicated here)

| Area | Project AI chat | Quick status |
|------|-----------------|--------------|
| Vault cleanup | [[Vault Standardization — Project AI chat]] | C0–C3 ✅ Mac; **P3b on HUE** (see above) |
| APEX Speed AR | [[APEX Speed AR — Project AI chat]] | Phase 2 live 06-12; phone import retest + commit pending |
| APEX TV | [[APEX TV — Project AI chat]] | IG credentials on HUE |
| Server / homelab UX | [[Rob's Server Hub — Project AI chat]] | Port :3001 hand-off open |
| Second Brain dashboard | [[Second Brain Dashboard — Project AI chat]] | Live on :3002 |
| Creator App | [[Creator App Project — Project AI chat]] | v2 brief linked; M1 shipped |
| PKbot | [[PKbot — Project AI chat]] | C3 P1 ✅ HUE `dev\pkbot`; MVP ticket open |
| Back Pain | [[Back Pain Dashboard — Project AI chat]] | C3 P2 ✅; v1.2 deploy on HUE |
| Games Arcade | [[Games Arcade — Project AI chat]] | Play-test + Bejeweled |
| Apex Security | [[Apex Security — Project AI chat]] | Website + blog automation; master doc in chat |
| Finance Copilot | [[Finance Copilot — Project AI chat]] | M1 scaffold ✅; npm + nginx deploy next |

---

## Message to Next Agent

Read **Active Handoff** and the **Parked work index** table above. **On HUE:** Odysseus stack fully healthy (embeddings + Browser MCP fixed — see Active Handoff for the recreate caveat); P3b repo copies + Graphify extractions on remaining repos still open. **On Mac:** apply the same embedding `.env` fixes. Pick one row from Parked work index before deep implementation.

Message left by: Cursor

---

## Reference — not read every session

> These sections document one-time setup facts, past incidents, and device-specific details. An agent does not need to load these unless the Active Handoff or Red Line explicitly references them.

### Auth snapshot (validated 2026-05-15)

- ✅ `ANTHROPIC_API_KEY`, `ANTHROPIC_AUTH_TOKEN`, `CLAUDE_CODE_PROVIDER_MANAGED_BY_HOST` — all NOT SET
- ✅ Claude Code v2.1.142; Pro sub on `schihlrob@gmail.com`; API console balance $0 (intentional)
- PowerShell profile at `C:\Users\<YOUR_WINDOWS_USER>\Documents\WindowsPowerShell\Microsoft.PowerShell_profile.ps1` clears `ANTHROPIC_AUTH_TOKEN` on shell init
- `robclaude.bat` at `C:\Users\<YOUR_WINDOWS_USER>\scripts\robclaude.bat` also clears `ANTHROPIC_AUTH_TOKEN`
- Cursor shell wrapper can error if launched from a path with an apostrophe (e.g. `YourVault`). Workaround: launch terminal in `C:\Users\<YOUR_WINDOWS_USER>` first, then `Set-Location` into the vault.
- If regression: `Write-Host "API_KEY: $(if ($env:ANTHROPIC_API_KEY) { 'SET' } else { 'NOT SET' })"`

### Creator App HUE setup

- **Repo:** `C:\Users\<YOUR_WINDOWS_USER>\projects\creator-hub`; double-click `scripts\up-local.cmd` to start
- Or: `docker compose -f docker-compose.yml -f relay/docker-compose.windows.yml up --build -d`
- Check: `http://127.0.0.1:7777/` · `/api/health` · `/health` · `/relay`
- Full detail: [[Creator App Project — HUE build & AI routing]]

### S20 Termux SSH facts

| Item | Value |
|------|-------|
| Tailscale IPv4 | `100.70.218.84` |
| SSH port | **8022** (Termux default) |
| Mac keypair | `~/.ssh/id_ed25519_termux_s20` |
| Termux username | run `whoami` on S20 |

```bash
ssh -i ~/.ssh/id_ed25519_termux_s20 -p 8022 TERMUX_USER@100.70.218.84
```

### Quick Handover (HUE → Mac)

1. Mac: Remote Login enabled (System Settings → Sharing)
2. `ssh <mac_user>@<mac_hostname>.local` from HUE
3. `cd ~/Documents/Obsidian/...` → `launch` → `/claude`
4. First prompt: "Read HANDOFF.md Active Handoff, continue current focus, keep HANDOFF + daily + AI Session in sync."

### OpenClaw + Hermes (setup 2026-05-15)

- `claw.exe` on PATH; `claw-local.cmd` uses qwen3
- Hermes Task Scheduler: 7:15 AM Brief, 7:30 AM Triage, 8:00 AM Sunday Patterns
- Telegram activation pending (bot token from Mac `~/.openclaw/openclaw.json`)
- Operating rules: [[Hermes + OpenClaw — Agent Safety Card]]

### Parked detours (not urgent)

- 2026 Tax Strategy — [[2026 Tax Strategy — Rob LLC + Deductions System]]; numbers → Ollama only
- Daily journal entry cross-year link — design session needed
- RemoteSave iPad — research before installing
- Plugin screenshot guide — Templater folder rule, Core Daily toggle, Periodic Notes fields

