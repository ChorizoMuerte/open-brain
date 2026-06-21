#!/usr/bin/env python3
"""
Clean up imported Apple Notes in Second Brain:
1. Remove ￼ (object replacement) characters
2. Remove duplicate title lines in body
3. Strip Apple Notes navigation boilerplate from content
"""

import os
import re
import argparse
from pathlib import Path

# Vault root = parent of `.claude/scripts`. Post-2026-06-12 PARA migration there
# is no single "Second Brain" folder, so we walk the whole vault and rely on
# is_imported_note() to scope which files get touched.
VAULT = Path(__file__).resolve().parents[2]
SKIP_DIRS = {".obsidian", ".git", ".claude", ".trash"}

OBJ_REPLACEMENT = '\ufffc'

# Boilerplate patterns from Forever Notes
BOILERPLATE_PATTERNS = [
    r'✱\s*Home\s*\|.*?←\s*Back\s*•\s*Next\s*→\s*',
    r'\d{2}\s+\w+\s*✱\s*Home\s*\|.*?→\s*',
]

def is_imported_note(content):
    """Check if a note was imported from Apple Notes."""
    return 'Originated: Apple Notes/' in content or 'apple_folder:' in content

def cleanup_note(filepath, dry_run=False):
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
    except (UnicodeDecodeError, OSError):
        return False

    if not is_imported_note(content):
        return False

    original = content

    # Remove ￼ characters
    content = content.replace(OBJ_REPLACEMENT, '')

    # Remove boilerplate navigation
    for pat in BOILERPLATE_PATTERNS:
        content = re.sub(pat, '', content)

    # Remove duplicate title line after ---
    # Pattern: "---\nTitle\nTitle\n" or "---\n\nTitle\nrest"
    # where the second "Title" repeats the H1 title
    lines = content.split('\n')
    h1_title = None
    for line in lines:
        m = re.match(r'^#\s+(.+)$', line)
        if m:
            h1_title = m.group(1).strip()
            break

    if h1_title:
        # Find the "---" separator and check if next non-empty line duplicates the title
        new_lines = []
        found_separator = False
        skip_next_title = True  # only skip first occurrence after ---
        for i, line in enumerate(lines):
            if line.strip() == '---' and not found_separator:
                found_separator = True
                new_lines.append(line)
                continue
            if found_separator and skip_next_title and line.strip() == h1_title:
                skip_next_title = False
                continue  # skip this duplicate title
            new_lines.append(line)
        content = '\n'.join(new_lines)

    # Clean up excessive whitespace
    content = re.sub(r' {3,}', ' ', content)
    content = re.sub(r'\n{4,}', '\n\n\n', content)

    # Clean up lines with just spaces
    content = re.sub(r'^\s+$', '', content, flags=re.MULTILINE)

    if content != original:
        if not dry_run:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)
        return True
    return False

def iter_notes():
    """Yield every .md file in the vault, skipping non-content dirs."""
    for path in VAULT.rglob("*.md"):
        if SKIP_DIRS.intersection(path.parts):
            continue
        yield path

def main():
    parser = argparse.ArgumentParser(description="Clean imported Apple Notes across the vault.")
    parser.add_argument("--dry-run", action="store_true",
                        help="Report files that would change without writing.")
    args = parser.parse_args()

    cleaned = 0
    total = 0
    for filepath in iter_notes():
        total += 1
        if cleanup_note(filepath, dry_run=args.dry_run):
            cleaned += 1
            if args.dry_run:
                print(f"  WOULD CLEAN: {filepath.relative_to(VAULT)}")

    verb = "would clean" if args.dry_run else "cleaned"
    print(f"Scanned {total} notes, {verb} {cleaned} imported notes")

if __name__ == "__main__":
    main()
