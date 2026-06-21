---
title: "MF — Ollama layer (extension)"
mf_role: extension-master
md_role: extension-master
mf_parent: "[[3. Resources/AI]]"
md_parent: "[[3. Resources/AI]]"
md_summary: "Pointer into AI.md + ollama skill; no duplicate model tables."
---

# OLLAMA.md — local Ollama (pointer)

> **MF role:** Extension master under the stack master **`AI.md`** (`md_role` kept as compatibility metadata).  
> **Repo root:** `YourVault/OLLAMA.md` is a stub — **edit** `Second Brain V2/OLLAMA.md` only.  
> **Preferences, models, and invoke command:** single source is **`AI.md`**. Read **`AGENTS.md`** first for privacy and routing (Ollama only on HUE).
>
> This file exists so tools that look for `OLLAMA.md` land in the right chain without duplicating content.

## Chain

1. `AGENTS.md`
2. `AI.md` — models, `/no_think`, PowerShell one-liner
3. `3. Resources/Vault Naming & Change Registry.md` — **before creating/renaming notes** (no `✱` in new titles; see aliases for legacy links)
4. `.claude/skills/ollama/SKILL.md` — skill behavior and when to route to Ollama

## Quick pointer

- **HUE:** Ollama-first for local text when policy allows — see **`AI.md`** § Ollama.
- **Mac / iPad:** skip Ollama for vault work — see **`AGENTS.md`**.

## Handoff protocol

Primary handoff location: **`HANDOFF.md`** at vault root — read Active Handoff block first.
Mirror a one-line bullet to today's daily note `> [!tip]` Current Focus after substantive work.
Every handoff message must include source attribution: `Message left by: Claude` / `Cursor` / `Gemini` / `Ollama`.
