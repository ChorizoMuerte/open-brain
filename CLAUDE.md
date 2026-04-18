# CLAUDE.md — vault instructions for Claude Code

---

## Before starting any task

1. Find the most recent daily note in `3. Daily/` (`YYYY-MM-DD.md`).
2. Read the `> [!tip] 🤖 Current Focus` callout — last bullet is the active context.

---

## Vault structure

| Folder | Purpose |
|--------|---------|
| `0. Inbox/` | Unprocessed captures |
| `1. Second Brain/` | Permanent notes, flat — no subfolders |
| `2. Settings/Templates/` | Note templates |
| `3. Daily/` | Daily notes |
| `.claude/scripts/` | Automation scripts |
| `.claude/commands/` | Slash commands |

---

## Conventions

- Internal links: `[[wikilinks]]`
- External links: `[text](url)`
- No reorg of Second Brain without being asked
- Log file creates/edits in today's daily note under `### Notes:`

---

## Slash commands

| Command | Purpose |
|---------|---------|
| `/launch` | Daily startup — current focus + optional Ollama systems check |

---

## Privacy

- Health, journal, and personal notes → local AI (Ollama) only
- Vault structure operations → Claude Code
