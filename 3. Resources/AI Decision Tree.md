---
title: MF — AI decision tree (annex)
mf_role: decision-annex
md_role: decision-annex
mf_parent: "[[3. Resources/AI]]"
md_parent: "[[3. Resources/AI]]"
md_summary: "Branching choices for which tool; authoritative tables live in AI.md (stack master)."
tags:
  - reference/protocol
  - ai
  - security
  - master-file
related:
  - "[[3. Resources/AI]]"
  - "[[Home Lab HUB]]"
  - "[[S20-AI-Node-Cheatsheet]]"
  - "[[Architect AI]]"
  - "[[Unified AI Gateway]]"
updated: 2026-04-20
para_bucket: resources
status: active
updated: 2026-05-04
---

# AI Decision Tree

> [!abstract] 📍 [[🏠 Home]] · [[🏠 Home#Resources|Resources]] · [[AI Architecture HUB]]

A protocol for choosing the right AI tool on my system — especially when working inside the Obsidian vault. Privacy-first and **Footprint-Optimized** by default. **Stack commander:** [[3. Resources/AI|AI.md]] — if this tree disagrees with `AI.md`, trust **`AI.md`** and update this note.

---

## My AI Stack (as of March 2026)

| Tool | Where it runs | Data goes to | Best for |
|---|---|---|---|
| **Ollama (S20 phone)** | Samsung S20 via Termux | Local network only | Private vault drafts, offline tasks |
| **Claude Code** | Mac terminal | Anthropic (cloud) | Multi-file vault work, tool chains, research |
| **Gemini CLI** | Mac terminal | Google (cloud) | **Web-aware research, technical coding, large-scale analysis** |
| **The Mesh (LiteLLM)** | MacBook / Home Base | Local (Routes traffic) | **Unified API for all local nodes** |
| **Brave Search MCP** | Local process → Brave API | Brave (cloud) | **Live web search — load on demand only, 1 call = 1 credit** |

---

## Cost Priority (check before routing)

> [!warning] Always exhaust cheaper tiers first
> 1. **Gemini CLI** — work API (`rob@apexdenver.com`), $0 to you → use for research, web, cross-checks
> 2. **Claude Code / Cursor Pro** — flat-rate subs, no per-call cost → complex vault work, IDE editing
> 3. **Ollama** — free local compute → private/sensitive content
> 4. **Brave Search MCP ⚠️** — per-call credits, load/remove per session → only when Gemini can't cover it

Authoritative cost table: [[3. Resources/AI|AI.md]] § Cost priority

---

## Decision Tree

```
START: I have a task
│
├── Does it involve PRIVATE vault content (journal, personal notes, health, finances)?
│   ├── YES → Use Ollama on S20 (local only)
│   │           model: qwen3:latest or llama3.2:3b
│   │           endpoint: http://<TAILSCALE_IP_EDGE>:11434
│   └── NO → Continue ↓
│
├── Is it a DATA-HEAVY task (Processing large databases, long logs, multiple files)?
│   ├── YES → CLOUD FOOTPRINT OPTIMIZATION:
│   │           1. Use Ollama (Local) for initial filtering/cleaning
│   │           2. Pass only refined data to Gemini/Claude if needed
│   └── NO → Continue ↓
│
├── Does it require reading/searching multiple vault files or tool use?
│   ├── YES → Use Claude Code (it has file access, web fetch, skill system)
│   └── NO → Continue ↓
│
├── Do you need LIVE WEB DATA (current events, URLs, external docs not in vault)?
│   ├── YES → Load Brave Search MCP explicitly for this session only:
│   │           claude mcp add brave-search -- npx -y @modelcontextprotocol/server-brave-search
│   │           ⚠️  1 search = 1 API credit (2,000/mo free tier)
│   │           ⚠️  Remove when done: claude mcp remove brave-search
│   │           ⚠️  Never leave connected during vault maintenance / routine ops
│   │           → Consider Gemini CLI first — it's web-aware and has no per-query cost
│   └── NO → Continue ↓
│
├── Is it a CODING task (scripts, regex, queries)?
│   ├── YES — in VS Code → Use Continue.dev (via The Mesh/Gateway)
│   ├── YES — in terminal → Use Gemini CLI (Fastest for public technical docs)
│   └── NO → Continue ↓
│
├── Is it general Q&A, web research, or a one-off question?
│   ├── PRIVATE data involved? → Ollama S20
│   ├── Public/general content? → Gemini CLI (High context, web-aware)
│   └── Needs vault context? → Claude Code
│
└── Is it a draft, summary, rewrite, or tag suggestion for a note?
    ├── Private note → Ollama S20 (qwen3:latest)
    └── General note → Use The Mesh (Points to Home Base/S20 depending on model)
```

---

## Quick Reference — Launch Commands & Endpoints

```bash
# 1. The Gateway (The Mesh Controller)
# Point Obsidian / VS Code here: http://localhost:4000
litellm --config config.yaml

# 2. Gemini CLI (Fast Research & Web)
gemini

# 3. Direct Node Access (Emergency/Fallback)
# Home Base (PC): http://<home-base-ip>:11434
# S20 Node: http://<TAILSCALE_IP_EDGE>:11434
```

---

## Related
- [[Home Lab HUB]] — Hardware and node layout
- [[Unified AI Gateway]] — Setup guide for Mesh routing
- [[Migration - S20 to Home Base]] — Moving inference to PC
- [[AI Architecture HUB]] — Citadel build phases 1–4, MCP roadmap, security architecture
