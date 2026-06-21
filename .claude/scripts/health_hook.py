#!/usr/bin/env python3
"""
Health hook: fires after Claude reads a daily note.
Detects unprocessed health-tagged entries and injects context
so Claude logs them to the right place automatically.
"""
import json
import sys
import os
import re
from pathlib import Path

# Second Brain (pc) = parent of `.claude/scripts`
VAULT = str(Path(__file__).resolve().parents[2])
SECOND_BRAIN = os.path.join(VAULT, "1. \U0001f3af Second Brain\U0001f9e0")

FAINTING_TAGS = ["#health/fainting"]
FAINTING_KEYWORDS = ["faint", "passed out", "blacked out", "lost consciousness", "syncope", "woke up on the floor", "seizure"]

BACK_PAIN_TAGS = ["#back-pain", "#location/lower-back", "#health/back"]
BACK_PAIN_KEYWORDS = ["back hurts", "back pain", "sciatic", "lower back", "herniated", "disc pain", "back seized", "lumbar"]

GENERAL_HEALTH_TAG = "#health"


def detect_type(content):
    lower = content.lower()
    has_fainting = any(t in content for t in FAINTING_TAGS) or (
        GENERAL_HEALTH_TAG in content and any(k in lower for k in FAINTING_KEYWORDS)
    )
    has_back_pain = any(t in content for t in BACK_PAIN_TAGS) or (
        GENERAL_HEALTH_TAG in content and any(k in lower for k in BACK_PAIN_KEYWORDS)
    )
    has_general_health = GENERAL_HEALTH_TAG in content
    return has_fainting, has_back_pain, has_general_health


def episode_note_exists(date):
    path = os.path.join(SECOND_BRAIN, f"Fainting - {date}.md")
    return os.path.exists(path)


def main():
    try:
        data = json.load(sys.stdin)
    except Exception:
        sys.exit(0)

    file_path = data.get("tool_input", {}).get("file_path", "").replace("\\", "/")

    if "0. Daily" not in file_path:
        sys.exit(0)

    if not os.path.exists(file_path):
        sys.exit(0)

    try:
        with open(file_path, encoding="utf-8") as f:
            content = f.read()
    except Exception:
        sys.exit(0)

    m = re.search(r"(\d{4}-\d{2}-\d{2})", os.path.basename(file_path))
    if not m:
        sys.exit(0)
    date = m.group(1)

    has_fainting, has_back_pain, has_general_health = detect_type(content)

    if not has_fainting and not has_back_pain and not has_general_health:
        sys.exit(0)

    tasks = []

    if has_fainting and not episode_note_exists(date):
        tasks.append(
            f"FAINTING: Create 'Fainting - {date}.md' in Second Brain using 'Fainting - 2026-04-15.md' as template. "
            f"Add collapsible callout to 'Fainting Log.md'."
        )

    if has_back_pain:
        tasks.append(
            f"BACK PAIN: Extract the back pain entry from the daily note. "
            f"Append a collapsible callout entry to 'Back Pain Log.md' with the date, pain level (if mentioned), "
            f"triggers, and a link to [[{date}]]. "
            f"Also append a dated entry to 'body check.md' under a ### {date} header if not already there."
        )

    if has_general_health and not has_fainting and not has_back_pain:
        tasks.append(
            f"GENERAL HEALTH: Add a row to the table in 'Health Events Log.md' with date {date}, "
            f"the health tag used, a one-line summary, and a link to [[{date}]]."
        )
    elif has_general_health:
        tasks.append(
            f"HEALTH LOG: Also add a row to 'Health Events Log.md' for date {date} linking to the relevant log note."
        )

    context = (
        f"HEALTH LOG TRIGGER: Daily note {date} has unprocessed health content. "
        f"Before other tasks, please read the daily note at {file_path.replace('/', os.sep)} and complete these:\n"
        + "\n".join(f"{i+1}. {t}" for i, t in enumerate(tasks))
        + f"\n4. Log new notes in today's daily note ### Notes: section."
    )

    print(json.dumps({
        "hookSpecificOutput": {
            "hookEventName": "PostToolUse",
            "additionalContext": context
        }
    }))


if __name__ == "__main__":
    main()
