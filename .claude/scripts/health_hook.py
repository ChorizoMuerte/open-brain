#!/usr/bin/env python3
"""
Generic Tag Hook — PostToolUse hook for Claude Code.
Fires after Claude reads any daily note, detects user-defined tags or keywords,
and injects context so Claude can act on them automatically.

Customize WATCH_RULES below with your own tags and response instructions.
Setup: add to .claude/settings.json as a PostToolUse hook on the Read matcher.
"""

import json
import sys
import os
from pathlib import Path

VAULT = Path(os.environ.get("OBSIDIAN_VAULT", Path.home() / "Documents/Obsidian/vault"))

# Define your own rules — each entry is (tags, keywords, instruction)
WATCH_RULES = [
    (
        ["#health", "#log/health"],
        ["symptoms", "not feeling well", "pain", "headache"],
        "Health content detected in today's daily note. Ask the user if they'd like to create a structured health log entry."
    ),
    # Add more rules here:
    # (["#idea"], ["eureka", "what if"], "New idea detected — ask if user wants to capture it as a permanent note."),
]


def main():
    try:
        hook_input = json.loads(sys.stdin.read())
    except Exception:
        sys.exit(0)

    if hook_input.get("tool_name") != "Read":
        sys.exit(0)

    file_path = hook_input.get("tool_input", {}).get("file_path", "")
    if "Daily" not in file_path and "3. Daily" not in file_path:
        sys.exit(0)

    try:
        content = Path(file_path).read_text(encoding="utf-8").lower()
    except Exception:
        sys.exit(0)

    messages = []
    for tags, keywords, instruction in WATCH_RULES:
        has_tag = any(tag.lower() in content for tag in tags)
        has_keyword = any(kw.lower() in content for kw in keywords)
        if has_tag or has_keyword:
            messages.append(instruction)

    if messages:
        print(json.dumps({
            "hookSpecificOutput": {
                "hookEventName": "PostToolUse",
                "additionalContext": "\n\n".join(messages)
            }
        }))

    sys.exit(0)


if __name__ == "__main__":
    main()
