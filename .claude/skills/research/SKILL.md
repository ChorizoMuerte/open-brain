---
name: research
description: Web research workflow. Use when the user asks to research a topic, find information online, summarize articles, or gather sources for a note. Fetches clean content and saves findings to the vault.
---

# Research Skill

## Workflow

1. **Clarify scope** — confirm the topic, depth (quick overview vs. deep dive), and where to save output
2. **Search** — use WebSearch to find relevant sources
3. **Extract** — use defuddle (`defuddle parse <url> --md`) for articles/docs, or WebFetch for pages not suited to defuddle
4. **Synthesize** — combine findings into a clean markdown summary; do not reproduce copyrighted text verbatim
5. **Save** — write output as a new note in `1. 🎯 Second Brain🧠/` or `00. Inbox/` depending on whether it's processed
6. **Link** — add `[[wikilinks]]` to related existing notes

## Output Format

```markdown
---
tags: [research, <topic-tag>]
source: <url>
date: <YYYY-MM-DD>
---

# <Title>

## Summary
<2-4 sentence overview>

## Key Points
- ...

## Sources
- [Title](url)
```

## Rules
- Always cite sources
- Use defuddle over WebFetch when available (more token-efficient)
- Save raw captures to Inbox; processed notes to Second Brain
- Link to existing vault notes where relevant
