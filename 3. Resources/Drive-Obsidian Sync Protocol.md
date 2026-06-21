---
aliases:
  - "✱ Drive-Obsidian Sync Protocol"
tags: [automation, sync, drive, obsidian, workstation]
primary_agent: gemini-workstation
updated: 2026-05-04
para_bucket: resources
status: active
---

# Drive-Obsidian Sync Protocol

> [!abstract] 📍 [[🏠 Home]] · [[🏠 Home#Resources|Resources]]

This protocol defines how to bridge the **Google Drive Library** and the **Obsidian Lab** using `.md` files and standardized naming conventions.

## 1. Naming Convention (The "A-" and "R-" Prefixes)

To ensure consistency, instant boundary recognition, and full compatibility with Windows (which does not allow colons in filenames), all filed items must use these dash-based prefixes:

- **A- MF- <Name>** = **APEX Master File.** The source of truth for work projects.
- **R- MF- <Name>** = **Rob Master File.** The source of truth for personal projects.
- **A- INDEX- <Name>** = **APEX Index File.**
- **R- INDEX- <Name>** = **Rob Index File.**
- **MF** = Stands for **Master File**. The primary control document for a project or area.

### Vault vs Drive wording

- **Drive / projects:** use **`MF-`** in filenames (`R- MF- …`, `A- MF- …`) for the **one** primary control doc per folder — see table above.
- **Vault / agent stack:** also use **MF** (**master file**) as the preferred wording in titles and prose. Canonical tool files stay named `AI.md`, `AGENTS.md`, `HANDOFF.md`, `CLAUDE.md`, `GEMINI.md`, and `OLLAMA.md`.
- **Compatibility bridge:** legacy metadata keys and legacy alias notes may remain during migration as redirects only; treat them as deprecated.

## 2. Sync Logic: "Mirror Notes"

| File Type | Drive Side | Obsidian Side | Action |
| :--- | :--- | :--- | :--- |
| **Master Files** | `A- MF- Name.md` | `A- MF- Name.md` | **Bidirectional Sync.** |
| **Data / Sheets** | `A- Data.gsheet` | `A- Data.md` | **Metadata Only.** |

## 3. Entry Point Standard

| Level | File Name | Role | Content |
| :--- | :--- | :--- | :--- |
| **L1: Root** | `A- MF- <Name>.md` | **The Master File** | Project status, mission, and high-level context. |
| **L2: Index** | `A- INDEX- <Name>.md` | **The Library Catalog** | Automated list of all files in the folder. |
| **L3: Concept** | `A- MOC- <Name>.md` | **The Map** | Thematic/workflow organization of ideas. |

## 4. The "MF-Bridge" Workflow (Automation Spec)

When an agent (Gemini/Claude) is asked to "sync" a project:

1. **Step 1: Identity Check.** Find the `A- MF-` (or `R- MF-`) master file in the Drive project folder.
2. **Step 2: Version Compare.** Compare the `updated` date in Obsidian frontmatter vs. the Drive file's "Last Modified" date.
3. **Step 3: Conflict Resolution.**
    - If Drive is newer: Pull text into Obsidian.
    - If Obsidian is newer: Push text to Drive `.md`.
    - If non-markdown: Update the "Snapshot" summary in the Obsidian metadata note.

## 4a. Push-only bridge (no AI, no Google API)

Obsidian usually lives **outside** the Drive-synced tree, so new `.md` files do **not** appear on Drive until something copies them. That copy can be plain filesystem (Drive for Desktop must show the target folder — e.g. `H:\My Drive\...`).

**On the Obsidian note** (satellite or master):

- **`drive_path`** (required): absolute folder on the machine, e.g. `H:\My Drive\1. R Projects\All Access therapy project`
- **`drive_export_name`** (optional): exact destination filename, e.g. `R- Round 2 Plan.md`. Use **`R- MF- ...`** only for the **one** master control doc per folder; other plans use `R- <Name>.md` until a later rename pass normalizes names.

**Command:** run `push_drive_mirror.py` (see `.claude/commands/push-drive-mirror.md`). Example:

```powershell
python "Second Brain (pc)\.claude\scripts\push_drive_mirror.py" --file "Second Brain (pc)\0. Daily\Round 2 Plan.md"
```

**Auto-run:** true “on save” sync needs a separate Obsidian plugin or watcher; this script is the **explicit** push you run (or wire into `/launch` / a daily checklist).

## 5. APEX Speed Run Implementation (Example)

- **Drive Mirror:** `H:\My Drive\1. R Projects\ASR Open Project\A- MF- Master.md`
- **Obsidian Mirror:** `1. 🎯 Second Brain🧠\A- MF- APEX Speed Run Master.md`
- **Metadata Note:** `1. 🎯 Second Brain🧠\A- MF- ASR Open Finance.md` (Links to `A- Data.gsheet`)

## 6. Security & Privacy

- **Workstation Account:** Use `rob@apexdenver.com` for all synced **`A-`** work files.
- **Exclusion:** Never sync personal journal, health, or "Personal-Misfiled" notes to the **`A-`** Drive structure.
- **Third-party shares:** Do not set `drive_path`, mirror, or run push/sync automation into **“Shared with me”** or another party’s Drive folders **unless** Rob **explicitly** names that path or file for this task (vault-wide rule: `AGENTS.md` → Privacy).
- **Rollback:** Always keep a "Local-Only" version history in the Obsidian vault before a major push.

## 7. Template Management

To maintain the "Mirror Note" system, use templates from the dedicated Drive folder:

- **Location:** `5. Settings/Templates/Drive/`
- **Primary Template:** `A-R Drive Master Template.md`

## 8. Command Hierarchy (Workstation Logic)

To keep the "Open Brain" organized, use these specific gateways:

- **`/launch`**: Launches the **Full Agent** (Claude Code). Use this for executing the "Mirror Note" syncs, renaming Drive folders, and complex multi-file workstation tasks.
- **`Ogemini` (alias `launch-gemini`)**: Launches the **Workstation Powerhouse** (Gemini CLI) for vault research, deep Drive mapping, and as a failover if Claude's API is unavailable.
- **`noknok`**: Connects to **Dwight (Local Manager)**. Use this for private vault maintenance, local Q&A, and teaching Dwight the "Open Brain" rules.
- **`gemini`**: Your **Strategic Powerhouse** (Me). Use for deep web research, mapping Drive architectures, and designing these protocols.

---

## 9. Next Actions

- [x] Create the `A-R Drive Master Template.md` mirror in the Drive project folder.
- [x] Test a "Push" of the Crowdfunder Strategy from Obsidian to the Drive mirror.
- [ ] Automate the "Snapshot" export for the ASR Finance sheet.
