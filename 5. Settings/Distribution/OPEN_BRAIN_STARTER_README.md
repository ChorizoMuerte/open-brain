---
tags: [starter, distribution, onboarding, template]
---

# OpenBrain Starter - One-Click Setup

This package is the shareable version of your vault:
- Keeps templates, structure, and system docs
- Removes local/private runtime files
- Replaces machine-specific paths/usernames with placeholders

## Walkthrough (start here)

- `5. Settings/Distribution/OPEN_BRAIN_WALKTHROUGH.md` — friend-facing guide (**Second Brain V2** canonical; paste into Google Doc *Open brain and second brain walkthrough*)

## For the vault owner (build the starter package)

From **Second Brain V2** run:

```powershell
cd "H:\My Drive\Personal\2. P Areas\Second Brain V2"
powershell -ExecutionPolicy Bypass -File ".\5. Settings\Distribution\build-open-brain-starter.ps1"
```

Outputs:
- `dist/OpenBrain-Starter/`
- `dist/OpenBrain-Starter.zip`

Share the zip with friends.

## For your friend (one-click initialize)

1. Unzip `OpenBrain-Starter.zip`
2. Open terminal in that folder
3. Run:

```powershell
powershell -ExecutionPolicy Bypass -File ".\5. Settings\Distribution\setup-open-brain.ps1"
```

What this does:
- Replaces `<YOUR_WINDOWS_USER>` with their username
- Replaces `YourVault` with their vault folder name
- Leaves sensitive/runtime files out of the package

Then they open the folder in Obsidian and can start immediately.

## What is intentionally excluded

- Personal daily notes and private logs
- Local sync/runtime state (`.obsidian/sync.json`, workspace snapshots)
- Local AI runtime memory and local settings (`.claude/settings.local.json`, `.claude/memory/`, `.claude/projects/`)
- Cursor local metadata (`.cursor/`)

## Plugin setup reference

Plugin configuration is the most common source of setup friction. Before troubleshooting anything else, check:

- **V2 (use this):** `5. Settings/Distribution/OPEN_BRAIN_V2_DAILY_NOTES_SETUP.md` — Core Daily Notes + Templater
- `5. Settings/Distribution/OPEN_BRAIN_PLUGIN_GUIDE.md` — per-plugin reference (Periodic Notes sections = V1 legacy)
- `5. Settings/Distribution/OPEN_BRAIN_PERIODIC_NOTES_SETUP.md` — **V1 only**

**Most common failure:** Templater folder rule missing. Fix: `0. Daily` → `5. Settings/Templates/📆 Daily.md` (inside **Second Brain V2**).

## Current goal

This is a practical "works now" one-click baseline for users who already have Claude/tools.
You can expand it later with:
- preflight dependency checks
- guided plugin install/verification
- optional module selection during setup

## Onboarding quality loop (do this every run)

After any real user setup, add one row to:

- `5. Settings/Distribution/OPEN_BRAIN_ONBOARDING_IMPROVEMENT_LOG.md`
- `5. Settings/Distribution/OPEN_BRAIN_ONBOARDING_QA.md` *(copy/paste template per onboarding run)*

This is the running log for friction, fixes, and process upgrades so onboarding gets better each time.

## Monthly security review

Run once per month:

- `5. Settings/Distribution/OPEN_BRAIN_MONTHLY_ONBOARDING_SECURITY_REVIEW.md`

Use it to roll up onboarding risk signals, Shannon usage/results, and escalation decisions.
