"""
migrate_journal_entries.py
Strip old iPhone Notes template structure from forever-notes day entries.

Removes:
  - Empty `Related:` / `Originated:` metadata fields
  - Old date echo line (e.g. "20 September")
  - Old nav line (✱ Home | ... | Today | ← Back • Next →)
  - Image placeholder characters (￼)
  - Standalone year line (e.g. "2025") → becomes ## 2025 section header

Adds:
  - ## YYYY section header before content (default 2025 unless year found in file)

Skips:
  - Files without the old nav pattern
  - Duplicate files ending in (2).md
  - Files whose name doesn't match "Journal DD Month.md"
"""

import re
import sys
from pathlib import Path

VAULT_DIR = Path(r"C:\Users\<YOUR_WINDOWS_USER>\Documents\Obsidian\YourVault\Second Brain (pc)\1. 🎯 Second Brain🧠")

OLD_NAV = re.compile(r'✱ Home \|')
IMAGE_PLACEHOLDER = '￼'
OLD_META = re.compile(r'^(Related:|Originated:)\s*$')
DATE_ECHO = re.compile(
    r'^\d{1,2}(?:st|nd|rd|th)? (January|February|March|April|May|June|July'
    r'|August|September|October|November|December)$', re.IGNORECASE
)
YEAR_STANDALONE = re.compile(r'^(20\d{2})$')
MONTH_NAMES = (
    'January','February','March','April','May','June',
    'July','August','September','October','November','December'
)

def is_day_entry(filename: str) -> bool:
    """Match 'Journal DD Month.md' — not duplicates or month/quarter stubs."""
    if ' (2).md' in filename:
        return False
    return bool(re.match(
        r'^Journal \d{1,2} (?:' + '|'.join(MONTH_NAMES) + r')\.md$',
        filename, re.IGNORECASE
    ))

def clean(content: str) -> tuple[str, bool]:
    """
    Returns (cleaned_content, was_changed).
    """
    if '✱ Home |' not in content:
        return content, False

    lines = content.split('\n')
    header = []
    body = []
    found_sep = False
    year = '2025'

    i = 0
    # Collect header (before first ---)
    while i < len(lines):
        line = lines[i]
        if line.strip() == '---':
            found_sep = True
            i += 1
            break
        if OLD_META.match(line.strip()):
            i += 1
            continue
        header.append(line)
        i += 1

    if not found_sep:
        # No separator found — just pass through unchanged
        return content, False

    # Collect body (after first ---)
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        if DATE_ECHO.match(stripped):
            i += 1
            continue
        if OLD_NAV.search(line):
            i += 1
            continue
        # Image placeholder — line is entirely placeholder chars
        if stripped and all(c == IMAGE_PLACEHOLDER for c in stripped):
            i += 1
            continue
        if IMAGE_PLACEHOLDER in stripped and stripped.replace(IMAGE_PLACEHOLDER, '').strip() == '':
            i += 1
            continue
        m = YEAR_STANDALONE.match(stripped)
        if m:
            year = m.group(1)
            i += 1
            continue

        body.append(line)
        i += 1

    # Strip leading/trailing blank lines from body
    while body and body[0].strip() == '':
        body.pop(0)
    while body and body[-1].strip() == '':
        body.pop()

    # Strip trailing blank lines from header
    while header and header[-1].strip() == '':
        header.pop()

    # Check if body already starts with a ## YYYY header
    if body and re.match(r'^## 20\d{2}', body[0]):
        year_block = []
    else:
        year_block = [f'## {year}', '']

    parts = header + ['', '---', ''] + year_block + body + ['']
    return '\n'.join(parts), True


def main(dry_run: bool = False):
    changed = []
    skipped = []
    errors = []

    for filepath in sorted(VAULT_DIR.glob('Journal *.md')):
        if not is_day_entry(filepath.name):
            continue
        try:
            content = filepath.read_text(encoding='utf-8')
            new_content, was_changed = clean(content)
            if was_changed:
                if not dry_run:
                    filepath.write_text(new_content, encoding='utf-8')
                changed.append(filepath.name)
                print(f"  {'[dry] ' if dry_run else ''}OK {filepath.name}")
            else:
                skipped.append(filepath.name)
        except Exception as e:
            errors.append((filepath.name, str(e)))
            print(f"  ERR {filepath.name}: {e}")

    print(f"\n{'[DRY RUN] ' if dry_run else ''}Updated: {len(changed)}  |  Already clean: {len(skipped)}  |  Errors: {len(errors)}")
    if errors:
        for fn, err in errors:
            print(f"    ERROR {fn}: {err}")


if __name__ == '__main__':
    dry = '--dry' in sys.argv
    main(dry_run=dry)
