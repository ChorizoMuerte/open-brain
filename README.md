# Open Brain

**What is this?** A sanitized, public template of a personal **AI second brain** — Obsidian for notes, [Claude Code](https://claude.ai/code) for agentic vault work, and optional **local Ollama** for private text tasks. Fork it, rename paths to match your machine, and grow your own system.

> Human Brain → Second Brain → AI Brain → Open Brain

---

## Quick start

1. **Clone** this repository (or use it as a GitHub template).
2. **Install [Claude Code](https://claude.ai/code)** so agents can read and edit the vault from the terminal.
3. **Optional — [Obsidian](https://obsidian.md)** — open the vault folder for the full note UI, graph, and plugins.
4. **Read the docs in this order** (extended forks may add more files; this minimal kit centers on one agent doc):
   - If your copy includes **`AGENTS.md`** and **`AI.md`** (recommended for multi-tool setups), read **AGENTS.md → AI.md → CLAUDE.md**.
   - Otherwise start with **[CLAUDE.md](CLAUDE.md)** — vault layout, conventions, slash commands, and the privacy split between cloud agents and local models.
5. **Templates** — copy or symlink the **[templates/](templates/)** folder into `2. Settings/Templates/` (see folder layout below), then wire Templater (or your preferred plugin) to that path.

Pick your depth:

---

## Architecture

High-level picture: your **vault** stays the source of truth; **local databases** (e.g. SQLite for memory MCP) should live **outside** the repo path so they never get pushed.

```mermaid
flowchart TB
  subgraph devices["Devices"]
    WS["Workstation"]
    MOB["Mobile"]
    MESH["Mesh VPN\n(Tailscale or similar)"]
  end
  subgraph tools["Tools"]
    CC["Claude Code"]
    OL["Ollama\n(local)"]
    OB["Obsidian"]
  end
  subgraph data["Data"]
    VAULT["Markdown vault\n(this repo)"]
    DB["Local DB\n(outside repo)"]
  end
  WS --- MESH
  MOB --- MESH
  WS --> CC
  WS --> OL
  WS --> OB
  MOB --> OB
  CC --> VAULT
  OL --> VAULT
  OB --> VAULT
  CC -. optional .-> DB
```

---

## Key files

| Path | Purpose |
|------|---------|
| [CLAUDE.md](CLAUDE.md) | Instructions for Claude Code: daily note focus, structure, `/launch`, privacy rules |
| `AGENTS.md` | *(Optional in extended forks)* Shared rules for every AI tool |
| `AI.md` | *(Optional in extended forks)* Unified tool preferences |
| [templates/](templates/) | Note templates (YouTube pipeline, daily, projects, health, etc.) |

---

## Level 1 — Second Brain only

Just the structure and templates. No AI required.

```
vault/
├── 0. Inbox/           ← captures and fleeting notes
├── 1. Second Brain/    ← permanent notes, logs, MOCs
├── 2. Settings/
│   └── Templates/      ← copy these into your vault
├── 3. Daily/           ← YYYY-MM-DD.md
```

**Setup:**
1. Copy the `templates/` folder into `2. Settings/Templates/` in your vault
2. Install [Obsidian Templater plugin](https://github.com/SilentVoid13/Templater)
3. Point Templater at your Templates folder
4. Enable the `yt-note` CSS snippet from `.obsidian/snippets/` in Obsidian (`Settings → Appearance → CSS Snippets`) — hides YAML properties on YouTube notes and adds the `[!reaction]` callout style

That's it. Use the templates when you create new notes.

---

## Level 2 — Second Brain + offline AI with Open Brain

Adds offline AI processing via Ollama and Claude Code — sensitive drafts can stay on your machine.

**Additional requirements:**
- [Claude Code](https://claude.ai/code)
- [Ollama](https://ollama.ai) running locally
- Python 3.10+ — `pip install youtube-transcript-api`

**What you get:**
- `/launch` slash command — reads your daily note, asks if Ollama should run a systems check
- YouTube pipeline — paste a URL in any daily note → transcript fetched → Ollama summarizes → structured vault note created automatically
- Health hook — write `#health` in a daily note → Claude detects it and creates a structured log entry

**Setup:**

1. Set your vault path:
```bash
export OBSIDIAN_VAULT="$HOME/Documents/Obsidian/YourVault"   # mac/linux
$env:OBSIDIAN_VAULT = "C:\path\to\vault"                     # windows
```

2. Link Claude commands:
```bash
# mac/linux
ln -s "/path/to/vault/.claude/commands" ~/.claude/commands

# windows (PowerShell)
New-Item -ItemType Junction -Path "$HOME\.claude\commands" -Target "path\to\vault\.claude\commands"
```

3. Add the health hook to `.claude/settings.json` in your vault:
```json
{
  "hooks": {
    "PostToolUse": [{
      "matcher": "Read",
      "hooks": [{ "type": "command", "command": "python path/to/.claude/scripts/health_hook.py", "timeout": 10 }]
    }]
  }
}
```

4. Schedule the YouTube processor (optional — or run manually with `/launch`):
```bash
# mac/linux cron — every Sunday 8pm
0 20 * * 0 OBSIDIAN_VAULT="$HOME/Documents/Obsidian/vault" python ~/.claude/scripts/youtube_processor.py
```

---

## Privacy

This template is **local-first by design**: Ollama runs on your hardware; you choose what leaves the machine when you use cloud models.

- **Do not commit secrets** — API keys, tokens, and passwords belong in a password manager or environment variables, not in markdown that syncs or pushes to GitHub.

**What [.gitignore](.gitignore) keeps out of the repo**

| Pattern | Why |
|---------|-----|
| `.obsidian/workspace*.json`, `.obsidian/workspace/` | Machine-specific UI state |
| `.obsidian/plugins/` | Plugin binaries and configs that may contain credentials |
| `.claude/youtube_processed.json`, `.claude/logs/` | Generated state and logs |
| `.claude/settings.local.json` | Personal overrides next to shared settings |
| `.DS_Store`, `Thumbs.db` | OS noise |

Review anything under `.obsidian/` before a public push; this `.gitignore` is a safety net, not a substitute for judgment.

---

## Templates

| Template | Use for |
|----------|---------|
| `🖥️ YouTube — Manual` | Manual YouTube capture |
| `🖥️ YouTube — AI Assisted` | Paste transcript, run Ollama prompt yourself |
| `🖥️ YouTube — Auto` | Agent fills everything — you just add your reaction |
| `📚 Book` | Book notes |
| `📝 Articles` | Article captures |
| `🎤 Podcast` | Podcast notes |
| `💡 Insight` | Concepts, frameworks, ideas |
| `🧠 Concept` | Permanent Zettelkasten notes |
| `👽 People` | Person notes |
| `🛠️ Project` | Project tracking |
| `🩺 Body Check` | Health and body tracking |
| `📆 Daily` | Daily note |

---

## Contributing

Improve a template, fix a script, add a new automation — open a PR. This grows as a community-maintained starter kit.

## License

MIT
