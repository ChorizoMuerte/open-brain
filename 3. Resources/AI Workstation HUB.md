---
aliases:
  - "✱ AI Workstation HUB"
cssclasses: [hide-properties]
tags: [hub, ai, workstation, drive, para]
drive_path: /Users/robschihl/Library/CloudStorage/GoogleDrive-rob@apexdenver.com/My Drive/
workstation_account: rob@apexdenver.com
updated: 2026-05-04
para_bucket: resources
status: active
---

# AI Workstation HUB

> [!abstract] 📍 [[🏠 Home]] · [[🏠 Home#Resources|Resources]]

The "Cockpit" for the Triad Architecture: bridging the Google Drive **Library**, the Obsidian **Lab**, and the AI **Scientist**.

## 🏗️ The Triad Architecture

| Component | Role | Logic | Status |
| :--- | :--- | :--- | :--- |
| **The Library (Drive)** | **Long-term Memory** | High-volume, unstructured research, PDFs, and media. | 🟢 Connected (H: Drive) |
| **The Lab (Obsidian)** | **Working Memory** | Structured notes, PARA, Zettelkasten, and active synthesis. | 🟢 Active Vault |
| **The Scientist (AI)** | **Synthesizer** | Proactive agents (Gemini, Claude, Ollama) moving data between Library and Lab. | 🟢 Multi-Agent |

---

## 🗺️ Workstation Map (Nested PARA)

### 1. The Workstation Root (Rob Only)
- **Path:** `/Users/robschihl/Library/CloudStorage/GoogleDrive-rob@apexdenver.com/My Drive/` (and `G:\My Drive\`)
- **Role:** Personal AI Hub & High-level Research workstation.
- **Tools:** Gemini Pro (via `rob@apexdenver.com`), AnythingLLM, Local Ollama.
- **Privacy:** Strictly private; no staff access.

### 2. The APEX Machine (Staff Shared)
- **Path:** `/Users/robschihl/Library/CloudStorage/GoogleDrive-rob@apexdenver.com/My Drive/APEX/APEX HUB folder ✱🗂️`
- **Role:** Professional execution, staff documentation, and marketing.
- **Tools:** Claude Code, Gemini (for work research), Shared Drives.
- **Privacy:** Shared with APEX staff as needed.

---

## 🤖 Agent Routing (Workstation Rules)

- **Gemini CLI (`gemini`):** **Primary Workstation Agent.** Use for deep research in the Library (Drive), analyzing large datasets, and public web-aware coding.
- **Claude Code (`robclaude`):** **Primary Lab Agent.** Use for precision editing in the vault, personal life admin, and complex multi-file synthesis.
- **Ollama (Local):** **Privacy Guard.** Use for strictly private/sensitive notes that must never leave Dwight.

---

## 🔗 Critical Workstation Links

- **Drive Library:** `/Users/robschihl/Library/CloudStorage/GoogleDrive-rob@apexdenver.com/My Drive/`
- **APEX Hub (Drive):** [[APEX Drive PARA Map]]
- **APEX Hub (Obsidian):** [[APEX HUB]]
- **AI Tooling Hub (MF — stack master):** [[3. Resources/AI|🤖 AI HUB]] — owns tool/model tables; `CLAUDE` / `GEMINI` / `OLLAMA` are extension masters under it.
- **Open Brain Vision:** [[Open Brain Master Plan]]

### Naming standard for workstation docs

- Default to **MF** wording in operations and architecture notes
- Allowed `MD` only for medical context or legacy compatibility references

---

## 🛠️ Workstation Commands (Spec)

- `push_drive_mirror.py` / `push_drive_mirror.ps1`: Copy **one** Lab note into a Drive folder from frontmatter (`drive_path`, optional `drive_export_name`). See [[Drive-Obsidian Sync Protocol]] §4a and `.claude/commands/push-drive-mirror.md`.
- `sync-workstation`: Index high-value Drive research into the Obsidian Lab.
- `audit-boundaries`: Verify that personal workstation folders haven't leaked into staff-shared zones.
- `research-deep`: Trigger a Gemini-led deep dive into a Drive folder and output a summary to Obsidian.

---

## 📅 Next Actions

- [ ] Rename `/Users/robschihl/Library/CloudStorage/GoogleDrive-rob@apexdenver.com/My Drive/Google AI Studio` to `4. 🤖 AI Workstation ✱🤖`.
- [ ] Add `drive_path` metadata to all top-level HUB notes.
- [ ] Prototype the `research-deep` command for APEX marketing research.
