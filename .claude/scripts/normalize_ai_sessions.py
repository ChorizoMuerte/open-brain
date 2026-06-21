#!/usr/bin/env python3
"""
Normalize AI session notes so new files stay queryable.

What this script does:
1) Finds all notes named "* — AI Session.md" under `6. AI`
2) Ensures required frontmatter fields exist:
   - para_bucket
   - ai_providers
   - source_channel
   - status
3) Ensures required tags exist:
   - session-log
   - ai-workflow
   - para/<bucket>
4) Writes changes in-place and prints a small report
"""

from __future__ import annotations

import re
from pathlib import Path

VAULT_ROOT = Path(r"C:\Users\<YOUR_WINDOWS_USER>\Documents\Obsidian\YourVault\Second Brain (pc)")
SESSIONS_ROOT = VAULT_ROOT / "6. AI"

REQUIRED_TAGS = ["session-log", "ai-workflow"]
REQUIRED_FIELDS = ["para_bucket", "ai_providers", "source_channel", "status"]


def split_frontmatter(text: str) -> tuple[str, str]:
    if text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        if end != -1:
            return text[4:end], text[end + 5 :]
    return "", text


def parse_tags(frontmatter: str) -> list[str]:
    match = re.search(r"^tags:\s*\[(.*?)\]\s*$", frontmatter, flags=re.MULTILINE)
    if not match:
        return []
    raw = match.group(1).strip()
    if not raw:
        return []
    parts = [piece.strip().strip('"').strip("'") for piece in raw.split(",")]
    return [p for p in parts if p]


def set_or_add_field(frontmatter: str, field: str, value: str) -> str:
    line = f"{field}: {value}"
    pattern = rf"^{re.escape(field)}:\s*.*$"
    if re.search(pattern, frontmatter, flags=re.MULTILINE):
        return re.sub(pattern, line, frontmatter, flags=re.MULTILINE)
    lines = frontmatter.strip("\n").splitlines()
    insert_at = len(lines)
    for idx, existing in enumerate(lines):
        if existing.startswith("related_daily:"):
            insert_at = idx
            break
    lines.insert(insert_at, line)
    return "\n".join(lines)


def infer_providers(path: Path, body: str, existing_tags: list[str]) -> list[str]:
    haystack = f"{path.as_posix()}\n{body}".lower()
    providers: list[str] = []

    if "claude" in haystack or "ai/claude" in existing_tags:
        providers.append("claude")
    if "gemini" in haystack:
        providers.append("gemini")
    if "ollama" in haystack or "llama" in haystack:
        providers.append("ollama")
    if "cursor" in haystack:
        providers.append("cursor")

    if not providers:
        providers = ["claude"]
    return providers


def infer_source_channel(body: str) -> str:
    low = body.lower()
    if "gemini cli" in low or "`gemini`" in low:
        return "gemini-cli"
    if "ollama" in low:
        return "ollama-cli"
    if "mobile" in low:
        return "mobile"
    if "claude.ai" in low or "claude web" in low or "export" in low:
        return "claude-web"
    return "cursor"


def normalize_session_file(path: Path) -> tuple[bool, list[str]]:
    text = path.read_text(encoding="utf-8")
    fm, body = split_frontmatter(text)
    if not fm:
        return False, ["missing_frontmatter"]

    changed = False
    notes: list[str] = []

    current_tags = parse_tags(fm)
    merged_tags = current_tags[:]
    for tag in REQUIRED_TAGS:
        if tag not in merged_tags:
            merged_tags.append(tag)

    para_match = re.search(r"^para_bucket:\s*(\S+)\s*$", fm, flags=re.MULTILINE)
    para_bucket = para_match.group(1).strip('"').strip("'") if para_match else "areas"
    para_tag = f"para/{para_bucket}"
    if para_tag not in merged_tags:
        merged_tags.append(para_tag)

    if merged_tags != current_tags:
        fm = set_or_add_field(fm, "tags", "[" + ", ".join(merged_tags) + "]")
        changed = True
        notes.append("tags")

    if not para_match:
        fm = set_or_add_field(fm, "para_bucket", "areas")
        para_bucket = "areas"
        changed = True
        notes.append("para_bucket")

    if not re.search(r"^ai_providers:\s*.+$", fm, flags=re.MULTILINE):
        providers = infer_providers(path, body, merged_tags)
        fm = set_or_add_field(fm, "ai_providers", "[" + ", ".join(providers) + "]")
        changed = True
        notes.append("ai_providers")

    if not re.search(r"^source_channel:\s*.+$", fm, flags=re.MULTILINE):
        channel = infer_source_channel(body)
        fm = set_or_add_field(fm, "source_channel", channel)
        changed = True
        notes.append("source_channel")

    if not re.search(r"^status:\s*.+$", fm, flags=re.MULTILINE):
        fm = set_or_add_field(fm, "status", "active")
        changed = True
        notes.append("status")

    if changed:
        updated = "---\n" + fm.rstrip() + "\n---\n" + body.lstrip("\n")
        path.write_text(updated, encoding="utf-8")

    return changed, notes


def main() -> int:
    if not SESSIONS_ROOT.exists():
        print(f"Sessions root not found: {SESSIONS_ROOT}")
        return 1

    targets = sorted(SESSIONS_ROOT.rglob("* — AI Session.md"))
    if not targets:
        print("No AI session files found.")
        return 0

    updated = 0
    skipped = 0
    report: list[str] = []
    for path in targets:
        changed, notes = normalize_session_file(path)
        if changed:
            updated += 1
            report.append(f"updated: {path.name} ({', '.join(notes)})")
        else:
            skipped += 1

    print(f"AI session normalize complete - {updated} updated, {skipped} unchanged")
    if report:
        for line in report:
            print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
