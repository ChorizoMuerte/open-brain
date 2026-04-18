# Open Brain

A minimal Second Brain starter kit for Obsidian. Clone it, fill it with your own life.

> Human Brain → Second Brain → AI Brain → Open Brain

Pick your level:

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

Adds offline AI processing via Ollama and Claude Code — nothing leaves your machine.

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
