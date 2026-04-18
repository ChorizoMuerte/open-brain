# /launch — Daily Startup (customize this)

This is a template. Replace the steps below with your own daily startup routine.

---

## What this command should do for YOU

Think about what you want Claude to check every time you start a session:

- What's your current focus? (a callout in your daily note, a project, a goal)
- What automations do you want to run? (YouTube queue, health logs, inbox triage)
- What context does Claude need before you start working?

---

## How to build your own

1. Edit this file with your actual workflow
2. Save it to `.claude/commands/launch.md` in your vault
3. Symlink `.claude/commands/` to `~/.claude/commands/` (see README setup)
4. Type `/launch` in Claude Code to run it

---

## Example structure

```markdown
## Step 1 — Read context
Read today's daily note. Report what's in my current focus callout.

## Step 2 — Ask about automation
Ask if I want to run: [your scripts here]

## Step 3 — Run scripts
If yes, run: [your script paths here]

## Step 4 — Hand off
Tell me what was done and what to focus on.
```

---

Build it around your life, not someone else's.
