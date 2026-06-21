# Citadel Skill

## What is the Citadel

The Citadel is Rob's concept for his entire personal AI knowledge system — the Second Brain vault + Open Brain agent layer + all AI tools (Claude, Gemini, Ollama) working together as a compounding personal intelligence. Defined in [[<Vault Owner>]]:

> "The Citadel — personal AI knowledge system built on collected open source information"

First articulated 2026-03-20: "I feel like I started the Citadel. It's with only two people right now, Claude and Gemini... Soon I'd like to have made my own AIs and train them so I have my own Citadel of open source information that I've collected."

## When to Invoke

Use `/citadel` when Rob wants:
- A high-level status check across the entire system
- Project velocity check — what's stalled, what's moving
- Phase progress review (Open Brain phases 1–4)
- To surface orphaned threads, unclosed loops, or stale plans
- Before a big work session to orient
- **Any security-sensitive change** (onboarding process updates, new integrations, external connectors, package/distribution changes, suspicious signals)

## Default behavior (security scope)

When security is involved, treat Citadel as **proactively invoked** (do not wait for Rob to say "/citadel"):

1. Run a short Citadel status pass first.
2. Surface risks and open loops before proposing implementation steps.
3. Record whether Shannon was run (or deferred) and why.
4. Push a concise owner summary into `HANDOFF.md` if risk posture or defaults changed.

## Workflow

1. **Read current state** — `HANDOFF.md` + today's daily note Current Focus
2. **Check Open Brain phases** — `1. 🎯 Second Brain🧠/✱ AI Architecture HUB.md` § Build Phases
3. **Surface open loops** — scan for unchecked `- [ ]` items in:
   - `6. AI/Claude Chats/MyOpenBrain/Phase 2 — Memory MCP Setup.md`
   - `1. 🎯 Second Brain🧠/✱ AI Architecture HUB.md`
   - `HANDOFF.md`
4. **Check AI stack health** — `AI.md` § AI Stack (are all services ✅?)
5. **Report** — produce a short brief:
   - What's complete
   - What's next (top 3)
   - What's stalled or orphaned
   - Any risks or blockers
6. **Security update lane (when relevant)** — look for:
   - New security guidance/tools related to Open Brain-style vault workflows
   - Notable upstream updates in referenced projects (`ballred/obsidian-claude-pkm`, `MarioPadilla/claude-vault`, Shannon)
   - Changes that should be captured in onboarding docs

> Respect AGENTS policy: external/API research remains **on-demand** unless Rob explicitly requests it in-session.

## Output Format

```
## Citadel Status — YYYY-MM-DD

### Complete
- ...

### Active / In Progress
- ...

### Stalled / Open Loops
- ...

### Risks
- ...

### Recommended next action
- ...
```

## Key Files

| File | Role |
|------|------|
| `HANDOFF.md` | Current session state |
| `✱ AI Architecture HUB.md` | Build phases 1–4, MCP roadmap |
| `6. AI/Claude Chats/MyOpenBrain/` | Session logs for Citadel work |
| `AI.md` | Stack health, tool status |
| `FORK.md` | Personal config layer, plugin status |
| `<Vault Owner>.md` | Identity note — Citadel concept origin |
