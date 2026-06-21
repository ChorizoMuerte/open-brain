# Open Brain — Second Brain (vault)

This folder is the **canonical Obsidian workspace**: templates, governance (MF) files, `.claude/` skills, and your note graph.

## What people feel vs what you ship

- **Second Brain** — what someone actually *lives in*: Obsidian structure, dailies, notes, their own graph over time. That is the product you talk about with friends (“how’s your second brain?”).
- **Open Brain** — the **distribution + governance + optional automation** layer you put on GitHub: scripts, manifests, onboarding, security cadence (Citadel / Shannon / improvement logs). A “one-click Open Brain” download is still a **Second Brain** folder they open in Obsidian; Open Brain is how you keep that package **consistent, documented, and safer** as more people use it.

**This folder is Second Brain V2** — the only active vault (Mac + HUE + Obsidian Sync). Legacy `Second Brain (pc)` / `Second Brain (macbook)` are frozen.

**Git remote (future):** [github.com/ChorizoMuerte/second-brain-v2](https://github.com/ChorizoMuerte/second-brain-v2) (private, empty until structure locked). V1 archive: [second-brain-pc](https://github.com/ChorizoMuerte/second-brain-pc).

## Before friend tests (run from this vault)

**Vault root:** `H:\My Drive\Personal\2. P Areas\Second Brain V2\` (Windows) or the Mac Google Drive path below.

**Paste safety:** each command must be on its **own line** (press Enter after each), or use **semicolons** in one paste — otherwise PowerShell can glue lines together (`...onelinecd` breaks everything).

**Easiest — `git-sync-check.ps1`:** it finds the repo root for you.

- If your prompt is **`...\YourVault>`** (workspace parent), run:

```powershell
powershell -ExecutionPolicy Bypass -File ".\git-sync-check.ps1"
```

- From **Second Brain V2** vault root, run:

```powershell
powershell -ExecutionPolicy Bypass -File ".\5. Settings\Distribution\git-sync-check.ps1"
```

That runs `fetch`, `status`, and both `git log` comparisons against `origin/master`.

**Manual alternative** — from **`YourVault`** (parent), paste this **whole block** once (one command per line):

```powershell
cd "H:\My Drive\Personal\2. P Areas\Second Brain V2"
git fetch origin
git status -sb
git log HEAD..origin/master --oneline
git log origin/master..HEAD --oneline
```

- Clean working tree + **both** `git log` one-liners empty ⇒ `master` matches `origin/master` for that fetch.
- Confirm **GitHub repo visibility** (public vs private) and branch protection match what you want *before* you share links.
- Build **`OpenBrain-Starter.zip`**, unzip to a temp folder, run `setup-open-brain.ps1`, open once in Obsidian, and walk **`OPEN_BRAIN_ONBOARDING_QA.md`** as a dry run.

## Source of truth, chain of command, and the last “yes”

**Track everything here first (Obsidian).** Credits, working context, and what agents should do next are **not** “GitHub first” — they live in the vault, then flow outward when you choose.

| Step | What | Where |
|------|------|--------|
| 1 | Current task and finish line | `HANDOFF.md` |
| 2 | Shared rules, devices, privacy, routing | `AGENTS.md` |
| 3 | Models, Ollama/Gemini defaults | `3. Resources/AI.md` |
| 4 | Tool-specific behavior | `CLAUDE.md` / `GEMINI.md` / `OLLAMA.md` as needed |
| 5 | Personal fork + **accreditations / upstream** (rollup) | `FORK.md` (especially *Upstream, credits, and open source*) |
| 6 | Living detail (hardware, services) | `6. AI/My Tech Stack.md` |
| 7 | **Public / friend-facing** copy (this README, GitHub About, starter zip blurb) | **Mirror** the headlines from the rows above; do not invent credits only on GitHub |
| 8 (last) | **Your yes** | You confirm the public text still matches the vault (one quick read). Until then, the chain is not “done” — Obsidian + MF files are always the authority |

Agents follow **`HANDOFF` → `AGENTS` → `AI` → …** as in `CLAUDE.md` (read order). This README is the **start of the story** for people who open the folder or the repo; the **end of the story** is still your notes + `FORK` + a deliberate **yes** before anything is treated as the official public accreditations list.

## Why friends do not get “one click” from the raw GitHub repo

A GitHub clone is a **developer mirror** of your full vault. It still includes thousands of personal notes unless you ship a **starter package** built from a manifest.

Obsidian also has no single “install vault from URL” button. Everyone must **File → Open folder** once. What we *can* automate is: **build a clean zip**, **replace placeholders**, **optional Claude junctions** — that is your real “one command” story.

## The actual one-click path (already in this vault)

Maintainer docs live here:

- `5. Settings/Distribution/OPEN_BRAIN_WALKTHROUGH.md` *(friend guide — synced to Google Doc)*
- `5. Settings/Distribution/OPEN_BRAIN_STARTER_README.md`
- `5. Settings/Distribution/OPEN_BRAIN_V2_DAILY_NOTES_SETUP.md` *(Core Daily + Templater)*
- `5. Settings/Distribution/OPEN_BRAIN_ONBOARDING_IMPROVEMENT_LOG.md` *(running log: friction, fixes, and process upgrades per onboarding run)*
- `5. Settings/Distribution/OPEN_BRAIN_ONBOARDING_QA.md` *(guided Q&A intake + security/adoption signals for each onboarding run)*
- `5. Settings/Distribution/OPEN_BRAIN_MONTHLY_ONBOARDING_SECURITY_REVIEW.md` *(monthly risk rollup + Shannon findings + escalation decisions)*

**You (build the shareable zip):**

```powershell
cd "H:\My Drive\Personal\2. P Areas\Second Brain V2"
powershell -ExecutionPolicy Bypass -File ".\5. Settings\Distribution\build-open-brain-starter.ps1"
```

Outputs `dist/OpenBrain-Starter/` and `dist/OpenBrain-Starter.zip` — share **the zip**, not the private monorepo.

**Your friend (after unzip):**

```powershell
powershell -ExecutionPolicy Bypass -File ".\5. Settings\Distribution\setup-open-brain.ps1"
```

Then open that folder in Obsidian. Placeholders like `<YOUR_WINDOWS_USER>` and `YourVault` get replaced for their machine.

Manifest and includes are in `5. Settings/Distribution/starter_manifest.json` (expand the `include_paths` list as you decide what is “template safe”).

## Quick first run from a full clone (not the starter zip)

If someone cloned the full repo for review only:

```powershell
powershell -ExecutionPolicy Bypass -File ".\setup.ps1"
```

That wrapper points at the same distribution scripts and prints Obsidian + junction steps.

## Distribution lanes (same story, different depth)

| Lane | What they get | Status |
|------|----------------|--------|
| **Second Brain — minimal** | Structure + templates, **little or no** automation (different daily/Periodic defaults possible). Good for “no strings” note-takers. | **Roadmap** — second manifest / variant docs (may borrow from older vault snapshots when you curate it). |
| **Open Brain — starter (current zip)** | `starter_manifest.json` build: governance MF chain, templates, `.claude/` skills/commands/scripts, empty dailies tree. One-click **zip + setup script**. | **Working now** — primary path for friends. |
| **Full repo clone** | Developer mirror of your real tree; **not** a safe “gift” without review. | You + trusted collaborators. |

## Two products (keep them separate)

| Product | What it is | Who uses it |
|--------|------------|-------------|
| **OpenBrain-Starter.zip** | Manifest-built, scrubbed, minimal personal data | Friends, public template repo, `Use this template` |
| **Full private repo** | Everything you use daily | You + trusted collaborators who need the real tree |

## More detail

- `1. Projects/Open Brain Master Plan.md` — modular packaging and distribution roadmap
- `FORK.md` — personal layer, plugin divergences, and **headline accreditations**; in a starter export, keep structure but empty “my divergences” for new users. When you ship to GitHub, the **README in this folder** (above) and `FORK` should agree — **Obsidian first**, then your **yes** on the public mirror
