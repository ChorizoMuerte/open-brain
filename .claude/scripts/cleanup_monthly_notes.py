#!/usr/bin/env python3
"""
Post-process monthly notes to remove Apple Notes navigation boilerplate
and ￼ (object replacement) characters from inlined journal entries.
"""

import os
import re
from pathlib import Path

# `Second Brain (pc)` folder
_SB = Path(__file__).resolve().parents[2]
SECOND_BRAIN = str(_SB / "1. 🎯 Second Brain🧠")

MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
          'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']

# Pattern: "DD Month ✱ Home | Month | Today | ← Back • Next →"
BOILERPLATE_PATTERN = re.compile(
    r'\d{2}\s+\w+\s*✱\s*Home\s*\|\s*\w+\s*\|\s*Today\s*\|\s*←\s*Back\s*•\s*Next\s*→\s*'
)

# Apple Notes object replacement character
OBJ_REPLACEMENT = '\ufffc'  # ￼

def clean_monthly_note(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    original = content

    # Remove boilerplate navigation from inlined entries
    content = BOILERPLATE_PATTERN.sub('', content)

    # Remove object replacement characters and surrounding whitespace
    content = content.replace(OBJ_REPLACEMENT, '')

    # Clean up excessive whitespace on lines (but preserve line breaks)
    lines = content.split('\n')
    cleaned_lines = []
    for line in lines:
        # Collapse multiple spaces but keep leading formatting
        if line.startswith('- **Day'):
            # Clean up the day entry lines
            line = re.sub(r'\s{2,}', ' ', line)
            # Remove trailing whitespace
            line = line.rstrip()
            # Remove year prefix if it's just the year with no content
            line = re.sub(r'(- \*\*Day \d+\*\*:)\s*\d{4}\s*$', r'\1 *(no entry)*', line)
        cleaned_lines.append(line)

    content = '\n'.join(cleaned_lines)

    # Remove empty day entries that are just noise
    content = re.sub(r'^- \*\*Day \d+\*\*:\s*\*\(no entry\)\*\s*$\n?', '', content, flags=re.MULTILINE)
    content = re.sub(r'^- \*\*Day \d+\*\*:\s*\(no entry\)\s*$\n?', '', content, flags=re.MULTILINE)
    content = re.sub(r'^- \*\*Day \d+\*\*:\s*$\n?', '', content, flags=re.MULTILINE)

    # Strip redundant year prefix from inline entries (year is in section header)
    content = re.sub(r'(- \*\*Day \d+\*\*:)\s*\d{4}\s+', r'\1 ', content)

    # Clean up multiple blank lines
    content = re.sub(r'\n{3,}', '\n\n', content)

    if content != original:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        return True
    return False

def main():
    for month in MONTHS:
        filepath = os.path.join(SECOND_BRAIN, f"{month}.md")
        if os.path.exists(filepath):
            changed = clean_monthly_note(filepath)
            status = "✓ cleaned" if changed else "  no changes"
            print(f"  {status}: {month}.md")
        else:
            print(f"  MISSING: {month}.md")

if __name__ == "__main__":
    main()
