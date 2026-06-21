#!/usr/bin/env python3
"""
Normalize Claude chat notes for discoverability and context-safe retrieval.

What this script does:
1) Ensures consistent frontmatter tags on imported Claude chat markdown files
2) Ensures each chat note has an inline hashtag block for easy Obsidian search
3) Creates/updates a dashboard note with Dataview queries designed to avoid
   loading large transcripts unless needed
"""

from __future__ import annotations

import re
from pathlib import Path

VAULT_ROOT = Path(r"C:\Users\<YOUR_WINDOWS_USER>\Documents\Obsidian\YourVault\Second Brain (pc)")
CHATS_DIR = VAULT_ROOT / "6. AI" / "Claude Chats"
DASHBOARD_FILE = CHATS_DIR / "00 Claude Chats Dashboard.md"

REQUIRED_TAGS = [
    "ai-chats",
    "claude",
    "official-export",
    "ai/claude",
    "ai/chat-archive",
    "referenceable",
    "context-safe",
]

BASE_HASHTAGS = [
    "#ai/claude",
    "#ai/chats",
    "#ai/chat-archive",
    "#referenceable",
    "#context-safe",
]

TOPIC_KEYWORDS = {
    "topic/coding": [
        "code",
        "coding",
        "python",
        "script",
        "programming",
        "developer",
        "github",
        "debug",
        "terminal",
        "api",
    ],
    "topic/obsidian-pkm": [
        "obsidian",
        "vault",
        "second brain",
        "zettel",
        "zettelkasten",
        "para",
        "daily note",
        "myopenbrain",
        "notion",
    ],
    "topic/ai-tools": [
        "claude",
        "gemini",
        "ollama",
        "cursor",
        "llm",
        "model",
        "openclaw",
        "anythingllm",
        "open webui",
    ],
    "topic/health": [
        "health",
        "therapy",
        "doctor",
        "medicine",
        "medication",
        "pain",
        "sauna",
        "sleep",
        "clinical",
    ],
    "topic/business": [
        "business",
        "pricing",
        "coaching",
        "work",
        "client",
        "sales",
        "calendar",
        "team",
        "membership",
    ],
    "topic/hardware-tech": [
        "printer",
        "bambu",
        "homelab",
        "dwight",
        "linux",
        "wifi",
        "iphone",
        "apple",
        "hardware",
        "3d",
    ],
    "topic/creative-media": [
        "youtube",
        "video",
        "music",
        "dj",
        "tiktok",
        "instagram",
        "content",
        "art",
        "design",
    ],
    "topic/life-admin": [
        "grocery",
        "shopping",
        "recipe",
        "finance",
        "tax",
        "insurance",
        "reminder",
        "schedule",
        "email",
    ],
}


def split_frontmatter(text: str) -> tuple[str, str, str]:
    if text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        if end != -1:
            frontmatter = text[4:end]
            body = text[end + 5 :]
            return "---\n", frontmatter, body
    return "", "", text


def parse_tags(frontmatter: str) -> list[str]:
    match = re.search(r"^tags:\s*\[(.*?)\]\s*$", frontmatter, flags=re.MULTILINE)
    if not match:
        return []
    raw = match.group(1).strip()
    if not raw:
        return []
    tags = [part.strip().strip('"').strip("'") for part in raw.split(",")]
    return [tag for tag in tags if tag]


def replace_or_add_tags(frontmatter: str, tags: list[str]) -> str:
    tag_line = "tags: [" + ", ".join(tags) + "]"
    if re.search(r"^tags:\s*\[.*?\]\s*$", frontmatter, flags=re.MULTILINE):
        return re.sub(r"^tags:\s*\[.*?\]\s*$", tag_line, frontmatter, flags=re.MULTILINE)
    lines = frontmatter.strip("\n").splitlines()
    insert_at = len(lines)
    for idx, line in enumerate(lines):
        if line.startswith("source:"):
            insert_at = idx + 1
            break
    lines.insert(insert_at, tag_line)
    return "\n".join(lines)


def replace_or_add_field(frontmatter: str, field: str, value: str) -> str:
    line = f"{field}: {value}"
    pattern = rf"^{re.escape(field)}:\s*.*$"
    if re.search(pattern, frontmatter, flags=re.MULTILINE):
        return re.sub(pattern, line, frontmatter, flags=re.MULTILINE)
    lines = frontmatter.strip("\n").splitlines()
    insert_at = len(lines)
    for idx, existing in enumerate(lines):
        if existing.startswith("summary:"):
            insert_at = idx + 1
            break
    lines.insert(insert_at, line)
    return "\n".join(lines)


def infer_topics(title: str, body: str) -> list[str]:
    # Limit scan size to keep run times predictable across many files.
    haystack = (title + "\n" + body[:12000]).lower()
    matches: list[str] = []
    for topic, keywords in TOPIC_KEYWORDS.items():
        if any(keyword in haystack for keyword in keywords):
            matches.append(topic)
    if not matches:
        matches.append("topic/misc")
    return matches


def build_hashtag_block(topic_tags: list[str]) -> str:
    topic_hashtags = [f"#{tag}" for tag in topic_tags]
    all_hashtags = BASE_HASHTAGS + topic_hashtags
    return "## Hashtags\n\n" + " ".join(all_hashtags) + "\n"


def upsert_hashtag_block(body: str, topic_tags: list[str]) -> tuple[str, bool]:
    new_block = build_hashtag_block(topic_tags)
    pattern = r"\n---\n\n## Hashtags\n\n.*?(?=\n\Z)"
    replacement = "\n---\n\n" + new_block.rstrip() + "\n"
    if re.search(pattern, body, flags=re.DOTALL):
        updated = re.sub(pattern, replacement, body, flags=re.DOTALL)
        return updated, updated != body
    updated = body.rstrip() + "\n\n---\n\n" + new_block
    return updated, True


def normalize_chat_file(path: Path) -> bool:
    original = path.read_text(encoding="utf-8")
    prefix, fm, body = split_frontmatter(original)

    changed = False
    title = path.stem
    topic_tags = infer_topics(title, body)
    if fm:
        title_match = re.search(r'^title:\s*"(.*)"\s*$', fm, flags=re.MULTILINE)
        if title_match:
            title = title_match.group(1).strip()
            topic_tags = infer_topics(title, body)

        current_tags = parse_tags(fm)
        merged_tags = current_tags[:]
        for tag in REQUIRED_TAGS:
            if tag not in merged_tags:
                merged_tags.append(tag)
        for tag in topic_tags:
            if tag not in merged_tags:
                merged_tags.append(tag)
        if merged_tags != current_tags:
            fm = replace_or_add_tags(fm, merged_tags)
            changed = True

        # Keep source consistent for Dataview queries.
        if "source:" not in fm:
            fm = fm.rstrip() + "\nsource: claude-export-json\n"
            changed = True
        primary = topic_tags[0] if topic_tags else "topic/misc"
        new_fm = replace_or_add_field(fm, "primary_topic", primary)
        if new_fm != fm:
            fm = new_fm
            changed = True

    body, hashtag_changed = upsert_hashtag_block(body, topic_tags)
    if hashtag_changed:
        changed = True

    if changed:
        if prefix:
            new_text = prefix + fm.rstrip() + "\n---\n" + body.lstrip("\n")
        else:
            # Very unlikely for imported chats, but keep safe behavior.
            fallback_fm = (
                "---\n"
                "title: \"Untitled\"\n"
                "date: 1970-01-01\n"
                "updated: 1970-01-01\n"
                "uuid: \n"
                "tags: [" + ", ".join(REQUIRED_TAGS) + "]\n"
                "source: claude-export-json\n"
                "summary: \n"
                "primary_topic: topic/misc\n"
                "---\n\n"
            )
            new_text = fallback_fm + body.lstrip("\n")
        path.write_text(new_text, encoding="utf-8")
    return changed


def write_dashboard() -> None:
    content = """---
title: Claude Chats Dashboard
date: 2026-04-20
tags: [meta, claude, ai-chats, dashboard, context-safe]
aliases: [Claude Chats Dashboard, Claude Chat Hub]
---

# Claude Chats Dashboard

Use this note as the entry point for Claude transcript retrieval.
It is optimized for low-context navigation (metadata first, transcript second).

## Context-Safe Workflow

1. Start here (do not open raw transcripts first).
2. Filter with Dataview/search by date/title/tags.
3. Open only 1-3 target chats for deeper extraction.
4. Summarize findings into a working note instead of loading many full transcripts.

## Recent Chats (Metadata Only)

```dataview
TABLE file.link AS Chat, date, updated, summary
FROM "6. AI/Claude Chats"
WHERE source = "claude-export-json"
AND file.name != "claude"
AND file.name != "00 Claude Chats Dashboard"
SORT date DESC
LIMIT 30
```

## By Month

```dataview
TABLE length(rows) AS Chats
FROM "6. AI/Claude Chats"
WHERE source = "claude-export-json"
AND file.name != "claude"
AND file.name != "00 Claude Chats Dashboard"
GROUP BY dateformat(date, "yyyy-MM") AS Month
SORT Month DESC
```

## By Topic

```dataview
TABLE length(rows) AS Chats
FROM "6. AI/Claude Chats"
WHERE source = "claude-export-json"
AND file.name != "claude"
AND file.name != "00 Claude Chats Dashboard"
GROUP BY primary_topic AS Topic
SORT length(rows) DESC
```

## Quick Search Tags

#ai/claude #ai/chats #ai/chat-archive #referenceable #context-safe
#topic/coding #topic/obsidian-pkm #topic/ai-tools #topic/health #topic/business #topic/hardware-tech #topic/creative-media #topic/life-admin

## Legacy Index

Main index note: [[claude]]
"""
    DASHBOARD_FILE.write_text(content, encoding="utf-8")


def main() -> int:
    if not CHATS_DIR.exists():
        print(f"Claude chats folder not found: {CHATS_DIR}")
        return 1

    updated = 0
    skipped = 0
    for path in CHATS_DIR.rglob("*.md"):
        if path.name in {"claude.md", "00 Claude Chats Dashboard.md"}:
            skipped += 1
            continue
        if "MyOpenBrain" in str(path.relative_to(CHATS_DIR)):
            # Leave manually curated notes untouched.
            skipped += 1
            continue
        if normalize_chat_file(path):
            updated += 1

    write_dashboard()
    print(f"Organized Claude chats - {updated} updated, {skipped} skipped")
    dashboard_text = f"Dashboard: {DASHBOARD_FILE}"
    try:
        print(dashboard_text)
    except UnicodeEncodeError:
        print(dashboard_text.encode("ascii", errors="replace").decode("ascii"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
