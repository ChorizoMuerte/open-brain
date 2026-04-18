#!/usr/bin/env python3
"""
Health Hook — PostToolUse hook for Claude Code.
Fires after Claude reads any daily note, detects health-related tags/keywords,
and injects context so Claude creates structured log entries automatically.

Config: set OBSIDIAN_VAULT env variable to your vault path.
Setup:  add to .claude/settings.json PostToolUse hook on Read matcher.
"""

import json
import sys
import os
import re
from pathlib import Path
from datetime import date

VAULT = Path(os.environ.get("OBSIDIAN_VAULT", Path.home() / "Documents/Obsidian/vault"))

FAINTING_TAGS = ["#health/fainting"]
FAINTING_KEYWORDS = ["faint", "passed out", "blacked out", "lost consciousness",
                     "syncope", "woke up on the floor", "seizure"]

BACK_PAIN_TAGS = ["#back-pain", "#location/lower-back", "#health/back"]
BACK_PAIN_KEYWORDS = ["back hurts", "back pain", "sciatic", "lower back",
                      "herniated", "disc pain", "back seized", "lumbar"]

FAINTING_LOG = VAULT / "1. Second Brain" / "Fainting Log.md"
BACK_PAIN_LOG = VAULT / "1. Second Brain" / "Back Pain Log.md"


def main():
    try:
        hook_input = json.loads(sys.stdin.read())
    except Exception:
        sys.exit(0)

    tool_name = hook_input.get("tool_name", "")
    if tool_name != "Read":
        sys.exit(0)

    file_path = hook_input.get("tool_input", {}).get("file_path", "")
    if "Daily" not in file_path and "3. Daily" not in file_path:
        sys.exit(0)

    try:
        content = Path(file_path).read_text(encoding="utf-8").lower()
    except Exception:
        sys.exit(0)

    today = date.today().isoformat()
    messages = []

    # Check fainting
    has_fainting_tag = any(tag.lower() in content for tag in FAINTING_TAGS)
    has_health_tag = "#health" in content
    has_fainting_keyword = any(kw in content for kw in FAINTING_KEYWORDS)
    episode_note = VAULT / "1. Second Brain" / f"Fainting - {today}.md"

    if (has_fainting_tag or (has_health_tag and has_fainting_keyword)) and not episode_note.exists():
        messages.append(
            f"HEALTH ALERT — fainting/syncope content detected in today's daily note. "
            f"Please: 1) Create a structured episode note at 'Fainting - {today}.md' "
            f"in Second Brain using the health frontmatter schema, "
            f"2) Add a collapsible entry to Fainting Log.md, "
            f"3) Confirm with the user what happened."
        )

    # Check back pain
    has_back_tag = any(tag.lower() in content for tag in BACK_PAIN_TAGS)
    has_back_keyword = any(kw in content for kw in BACK_PAIN_KEYWORDS)
    back_note = VAULT / "1. Second Brain" / f"Back Pain - {today}.md"

    if (has_back_tag or has_back_keyword) and not back_note.exists():
        messages.append(
            f"HEALTH ALERT — back pain content detected in today's daily note. "
            f"Please: 1) Create a structured entry at 'Back Pain - {today}.md', "
            f"2) Add a collapsible entry to Back Pain Log.md."
        )

    if messages:
        output = {
            "hookSpecificOutput": {
                "hookEventName": "PostToolUse",
                "additionalContext": "\n\n".join(messages)
            }
        }
        print(json.dumps(output))

    sys.exit(0)


if __name__ == "__main__":
    main()
