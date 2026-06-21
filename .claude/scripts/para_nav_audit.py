"""
para_nav_audit.py — Scan vault for notes missing PARA nav bars or para_bucket frontmatter.

Usage (from vault root):
    python .claude/scripts/para_nav_audit.py
    python .claude/scripts/para_nav_audit.py --fix-suggestions   # print suggested nav bar for each note
    python .claude/scripts/para_nav_audit.py --dir "1. 🎯 Second Brain🧠"  # scope to one folder

Output: two lists — (1) notes missing para_bucket frontmatter, (2) notes missing 📍 nav bar callout.
Excludes: templates, daily notes, session logs, Clippings, .obsidian config files.
"""

import os
import re
import sys
import argparse
from pathlib import Path

VAULT_ROOT = Path(__file__).resolve().parents[2]  # .claude/scripts → .claude → Second Brain (pc) root
SECOND_BRAIN = VAULT_ROOT / "1. \U0001f3af Second Brain\U0001f9e0"

EXCLUDE_DIRS = {".obsidian", ".claude", "Clippings", "0. Daily", "6. AI", "5. Settings"}
EXCLUDE_PATTERNS = [
    re.compile(r"^\d{4}-\d{2}-\d{2}"),  # daily notes
    re.compile(r"— AI Session"),         # session logs
    re.compile(r"TEMPLATE|Template"),    # templates
]

NAV_BAR_PATTERN = re.compile(r"> \[!abstract\].*📍.*\[\[🏠 Home\]\]", re.IGNORECASE)
PARA_BUCKET_PATTERN = re.compile(r"^para_bucket\s*:", re.MULTILINE)
FRONTMATTER_PATTERN = re.compile(r"^---\s*\n(.*?)\n---", re.DOTALL)


def should_skip(path: Path) -> bool:
    for part in path.parts:
        if part in EXCLUDE_DIRS:
            return True
    name = path.stem
    for pat in EXCLUDE_PATTERNS:
        if pat.search(name):
            return True
    return False


def scan_vault(root: Path) -> tuple[list, list]:
    missing_bucket = []
    missing_nav = []

    for md_file in root.rglob("*.md"):
        if should_skip(md_file):
            continue
        try:
            content = md_file.read_text(encoding="utf-8")
        except Exception:
            continue

        has_bucket = bool(PARA_BUCKET_PATTERN.search(content))
        has_nav = bool(NAV_BAR_PATTERN.search(content))

        rel = md_file.relative_to(VAULT_ROOT)

        if not has_bucket:
            missing_bucket.append(str(rel))
        if not has_nav:
            missing_nav.append(str(rel))

    return sorted(missing_bucket), sorted(missing_nav)


def suggest_nav(path: Path) -> str:
    name = path.stem
    # Rough heuristic: hub notes → areas, project notes → projects
    if "HUB" in name or "hub" in name.lower():
        bucket = "Areas"
        anchor = "Areas"
    elif any(w in name.lower() for w in ["project", "app", "build", "dev", "launch"]):
        bucket = "Projects"
        anchor = "Projects"
    else:
        bucket = "Resources"
        anchor = "Resources"
    return f"> [!abstract] 📍 [[🏠 Home]] · [[🏠 Home#{anchor}|{bucket}]] · [[Parent HUB — fill me in]]"


def main():
    parser = argparse.ArgumentParser(description="Audit PARA nav bars in vault notes")
    parser.add_argument("--dir", default=None, help="Sub-directory to scan (relative to vault root)")
    parser.add_argument("--fix-suggestions", action="store_true", help="Print suggested nav bar for each missing note")
    args = parser.parse_args()

    root = VAULT_ROOT / args.dir if args.dir else VAULT_ROOT

    sys.stdout.reconfigure(encoding="utf-8")
    print(f"Scanning: {root}\n")
    missing_bucket, missing_nav = scan_vault(root)

    print(f"=== Missing para_bucket frontmatter ({len(missing_bucket)} notes) ===")
    for f in missing_bucket:
        print(f"  {f}")

    print(f"\n=== Missing nav bar callout ({len(missing_nav)} notes) ===")
    for f in missing_nav:
        print(f"  {f}")
        if args.fix_suggestions:
            suggestion = suggest_nav(VAULT_ROOT / f)
            print(f"    Suggested: {suggestion}")

    total = len(set(missing_bucket) | set(missing_nav))
    print(f"\nTotal notes needing attention: {total}")
    print("\nNext: add para_bucket + nav bar per AGENTS.md PARA Navigation Bar section.")


if __name__ == "__main__":
    main()
