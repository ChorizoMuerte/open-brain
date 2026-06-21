---
name: defuddle
description: Extract clean markdown from web pages using Defuddle, removing clutter to save tokens. Use instead of WebFetch for articles, blog posts, documentation, and any text-heavy web pages.
---

# Defuddle Skill

Source: https://github.com/kepano/obsidian-skills

## When to Use

Prefer defuddle over WebFetch for:
- Articles and blog posts
- Documentation pages
- Any content-heavy web page where you want clean markdown

Use WebFetch instead for:
- Pages that require JavaScript rendering
- Pages where you need specific HTML structure
- When defuddle is unavailable

## Installation

```bash
npm install -g defuddle
```

## Commands

```bash
# Primary: extract as markdown (always use --md for token efficiency)
defuddle parse <url> --md

# Save directly to file
defuddle parse <url> --md > output.md

# JSON output (includes both HTML and markdown)
defuddle parse <url> --json

# Extract specific metadata
defuddle parse <url> -p title
defuddle parse <url> -p description
defuddle parse <url> -p domain
```

## Workflow

1. Use `defuddle parse <url> --md` to fetch and clean the page
2. Synthesize the content — do not reproduce verbatim (copyright)
3. Save to `00. Inbox/` as a capture, or directly to Second Brain if processed
4. Add frontmatter with source URL and date

## Output Template

```markdown
---
tags: [research, <topic>]
source: <url>
date: <YYYY-MM-DD>
---

# <Title from defuddle>

<Synthesized content>
```
