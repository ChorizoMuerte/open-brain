#!/usr/bin/env python3
"""
Integrate Apple Notes Import → Second Brain & Journal Structure
Reads notes from the temp import folder, converts to Obsidian format,
and places in the correct vault location.
"""

import os
import re
import sys
import json
from pathlib import Path
from datetime import datetime

# ── Paths (`Second Brain (pc)` folder) ─────────────────────────────────────
_SB = Path(__file__).resolve().parents[2]
TEMP_ROOT = str(_SB / "00. Inbox" / "📱 Apple Notes Import")
SECOND_BRAIN = str(_SB / "1. 🎯 Second Brain🧠")

# ── Template formats ────────────────────────────────────────────────────────

def template_permanent(title, body, tags, hub="", related="", originated=""):
    tag_str = " ".join(f"#{t}" for t in tags)
    return f"""# {title}

{tag_str}
Hub: {hub}
Related: {related}
Originated: {originated}

---
{body}
"""

def template_book(title, body, author="", created=""):
    return f"""# {title}
#### Metadata
- Title:: {title}
- Author:: {author}
- Medium:: #literature/books
- Status:: #inprogress
- Created Date:: {created}
- Hub::
- Related::
---
## Summary

{body}
"""

def template_people(title, body, hub="", related="", originated=""):
    return f"""# {title}

#reference/people
Hub: {hub}
Related: {related}
Originated: {originated}

---
## About

{body}
"""

def template_meeting(title, body, date="", hub=""):
    return f"""# {title}

#meeting
Date:: {date}
Attendees::
Hub:: {hub}
Related::

---
## Notes

{body}
"""

def template_project(title, body, created="", hub=""):
    return f"""# {title}

#project
Hub: {hub}
Related:
Status:: #inprogress
Start Date:: {created}
Target Date::

---
## Goal
-

## Notes

{body}
"""

def template_reference(title, body, tags, hub="", related="", originated=""):
    tag_str = " ".join(f"#{t}" for t in tags)
    return f"""# {title}

{tag_str}
Hub: {hub}
Related: {related}
Originated: {originated}

---
## Notes

{body}
"""

# ── Helpers ──────────────────────────────────────────────────────────────────

def parse_note(filepath):
    """Parse an exported note: extract frontmatter and body."""
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Extract YAML frontmatter (simple key: value parsing, no yaml lib needed)
    meta = {}
    body = content
    fm_match = re.match(r'^---\s*\n(.*?)\n---\s*\n', content, re.DOTALL)
    if fm_match:
        fm_text = fm_match.group(1)
        for line in fm_text.split('\n'):
            line = line.strip()
            if ':' in line and not line.startswith('-') and not line.startswith('#'):
                key, _, val = line.partition(':')
                key = key.strip()
                val = val.strip().strip('"').strip("'")
                if val:
                    meta[key] = val
        body = content[fm_match.end():]

    # Strip the H1 title line (already in filename)
    body = re.sub(r'^#\s+.*?\n+', '', body, count=1).strip()

    return meta, body

def has_meaningful_content(body):
    """Check if a note body has actual content beyond template/navigation."""
    # Strip whitespace and common template elements
    cleaned = body.strip()
    # Remove common navigation/template lines
    nav_patterns = [
        r'✱.*', r'\[\[.*?\]\]', r'---', r'^\s*$',
        r'#\w+', r'Hub:.*', r'Related:.*', r'Originated:.*',
    ]
    for pat in nav_patterns:
        cleaned = re.sub(pat, '', cleaned, flags=re.MULTILINE)
    cleaned = cleaned.strip()
    # If after stripping all template cruft, there's less than 10 chars, it's empty
    return len(cleaned) > 10

def sanitize_title(name):
    """Convert filename to a clean Title Case note name."""
    # Remove .md extension
    name = re.sub(r'\.md$', '', name)
    # Remove leading special chars
    name = re.sub(r'^[#\-\s]+', '', name)
    # Clean up multiple spaces
    name = re.sub(r'\s+', ' ', name).strip()
    return name or "Untitled"

def safe_filename(title):
    """Make a safe filename from a title."""
    name = re.sub(r'[/\\:*?"<>|]', '-', title)
    name = re.sub(r'\s+', ' ', name).strip()
    return name[:200]

def get_existing_notes():
    """Get set of existing note filenames in Second Brain (lowercase for comparison)."""
    existing = set()
    for f in os.listdir(SECOND_BRAIN):
        if f.endswith('.md'):
            existing.add(f.lower())
    return existing

def extract_created_date(meta):
    """Extract a clean date string from metadata."""
    created = meta.get('created', '')
    if isinstance(created, str):
        # Try to parse "Saturday, March 22, 2025 at 10:31:38 PM" format
        match = re.search(r'(\w+)\s+(\d+),?\s+(\d{4})', created)
        if match:
            return f"{match.group(1)} {match.group(2)}, {match.group(3)}"
    return str(created)[:20] if created else ""

def extract_year_month(meta):
    """Extract year and month number from created date."""
    created = meta.get('created', '')
    if isinstance(created, str):
        month_map = {
            'january': 1, 'february': 2, 'march': 3, 'april': 4,
            'may': 5, 'june': 6, 'july': 7, 'august': 8,
            'september': 9, 'october': 10, 'november': 11, 'december': 12
        }
        match = re.search(r'(\w+)\s+\d+,?\s+(\d{4})', created)
        if match:
            month_name = match.group(1).lower()
            year = int(match.group(2))
            month_num = month_map.get(month_name, 0)
            return year, month_num
    return None, None

def is_day_named_journal(filename):
    """Check if filename matches Forever Notes day pattern like '01 January.md'."""
    return bool(re.match(r'^\d{2}\s+(January|February|March|April|May|June|July|August|September|October|November|December)', filename))

def get_month_abbrev(month_name):
    """Convert full month name to 3-letter abbreviation."""
    abbrevs = {
        'January': 'Jan', 'February': 'Feb', 'March': 'Mar',
        'April': 'Apr', 'May': 'May', 'June': 'Jun',
        'July': 'Jul', 'August': 'Aug', 'September': 'Sep',
        'October': 'Oct', 'November': 'Nov', 'December': 'Dec'
    }
    return abbrevs.get(month_name, month_name[:3])

# ── Folder-specific template routing ────────────────────────────────────────

def get_template_for_folder(rel_path):
    """Determine which template to use based on the note's folder."""
    path_lower = rel_path.lower()
    if '✱ books' in path_lower:
        return 'book'
    elif '✱ people' in path_lower:
        return 'people'
    elif '✱ meeting' in path_lower:
        return 'meeting'
    elif '✱ projects' in path_lower:
        return 'project'
    elif '✱ recipes' in path_lower:
        return 'recipe'
    elif '✱ coaching' in path_lower:
        return 'reference'
    elif '✱ health' in path_lower:
        return 'reference'
    elif '✱ whiteboards' in path_lower:
        return 'whiteboard'
    elif 'para' in path_lower:
        return 'permanent'
    elif 'misc' in path_lower:
        return 'reference'
    elif 'brain dump' in path_lower:
        return 'permanent'
    elif 'review' in path_lower:
        return 'permanent'
    elif 'unsorted' in path_lower:
        return 'permanent'
    elif 'journal' in path_lower:
        return 'journal'
    return 'permanent'

def apply_template(template_type, title, body, meta):
    """Apply the appropriate template to a note."""
    created = extract_created_date(meta)
    apple_folder = meta.get('apple_folder', '')

    if template_type == 'book':
        return template_book(title, body, created=created)
    elif template_type == 'people':
        return template_people(title, body, originated=f"Apple Notes/{apple_folder}")
    elif template_type == 'meeting':
        return template_meeting(title, body, date=created)
    elif template_type == 'project':
        return template_project(title, body, created=created)
    elif template_type == 'recipe':
        return template_reference(title, body, tags=['reference/recipe'],
                                  originated=f"Apple Notes/{apple_folder}")
    elif template_type == 'reference':
        return template_reference(title, body, tags=['reference/concept'],
                                  originated=f"Apple Notes/{apple_folder}")
    elif template_type == 'whiteboard':
        return template_reference(title, body, tags=['reference/whiteboard'],
                                  originated=f"Apple Notes/{apple_folder}")
    else:  # permanent
        return template_permanent(title, body, tags=['permanent'],
                                  originated=f"Apple Notes/{apple_folder}")

# ── Main processing ─────────────────────────────────────────────────────────

def process_all():
    existing = get_existing_notes()
    stats = {
        'added_to_second_brain': 0,
        'journal_entries_merged': 0,
        'skipped_empty': 0,
        'skipped_duplicate': 0,
        'skipped_whiteboard': 0,
        'errors': 0,
    }
    # Track journal entries to add to monthly notes
    monthly_entries = {}  # month_abbrev -> list of (year, day, title, brief_content)
    added_notes = []  # track all notes added
    skipped_notes = []
    odd_notes = []  # notes that need user attention

    # Walk all notes in temp folder
    for root, dirs, files in os.walk(TEMP_ROOT):
        for filename in sorted(files):
            if not filename.endswith('.md') or filename.startswith('📋'):
                continue

            filepath = os.path.join(root, filename)
            rel_path = os.path.relpath(filepath, TEMP_ROOT)

            try:
                meta, body = parse_note(filepath)
            except Exception as e:
                print(f"  ERROR parsing {rel_path}: {e}", file=sys.stderr)
                stats['errors'] += 1
                continue

            title = sanitize_title(filename)
            template_type = get_template_for_folder(rel_path)

            # ── Handle Journal day-named notes ──────────────────────────
            if template_type == 'journal' and is_day_named_journal(filename):
                if not has_meaningful_content(body):
                    stats['skipped_empty'] += 1
                    skipped_notes.append(f"EMPTY DAY: {filename}")
                    continue

                # Extract day number and month
                match = re.match(r'^(\d{2})\s+(\w+)', filename)
                if match:
                    day = match.group(1)
                    month_full = match.group(2)
                    month_abbrev = get_month_abbrev(month_full)
                    year, _ = extract_year_month(meta)
                    year_str = str(year) if year else "undated"

                    # Collect for monthly note update
                    if month_abbrev not in monthly_entries:
                        monthly_entries[month_abbrev] = []

                    # Truncate body for inline display (first 200 chars)
                    brief = body[:300].replace('\n', ' ').strip()
                    if len(body) > 300:
                        brief += "..."

                    monthly_entries[month_abbrev].append({
                        'year': year_str,
                        'day': day,
                        'title': title,
                        'content': brief,
                        'full_body': body,
                        'has_long_content': len(body) > 300,
                    })
                    stats['journal_entries_merged'] += 1
                    continue

            # ── Handle other journal notes (non-day-named) ──────────────
            if template_type == 'journal' and not is_day_named_journal(filename):
                if not has_meaningful_content(body):
                    stats['skipped_empty'] += 1
                    skipped_notes.append(f"EMPTY: {filename}")
                    continue
                # Treat as permanent note for Second Brain
                template_type = 'permanent'

            # ── Skip empty notes ────────────────────────────────────────
            if not has_meaningful_content(body):
                stats['skipped_empty'] += 1
                skipped_notes.append(f"EMPTY: {rel_path}")
                continue

            # ── Skip whiteboards (mostly image content) ─────────────────
            if template_type == 'whiteboard' and not has_meaningful_content(body):
                stats['skipped_whiteboard'] += 1
                skipped_notes.append(f"WHITEBOARD: {filename}")
                continue

            # ── Check for duplicates ────────────────────────────────────
            safe_name = safe_filename(title) + ".md"
            if safe_name.lower() in existing:
                stats['skipped_duplicate'] += 1
                skipped_notes.append(f"DUPLICATE: {title} (already in Second Brain)")
                continue

            # ── Flag odd notes ──────────────────────────────────────────
            # Notes with very short cryptic titles
            if len(title) <= 2 or title in ['Th', '20', '26']:
                odd_notes.append(f"ODD TITLE: '{title}' from {rel_path}")
            # Notes from #daily or #whiteboard tags
            if '#daily' in body.lower() or '#whiteboard' in body.lower():
                odd_notes.append(f"DAILY/WHITEBOARD TAG: '{title}' from {rel_path}")

            # ── Apply template and write ────────────────────────────────
            new_content = apply_template(template_type, title, body, meta)
            dest_path = os.path.join(SECOND_BRAIN, safe_name)

            with open(dest_path, 'w', encoding='utf-8') as f:
                f.write(new_content)

            existing.add(safe_name.lower())
            stats['added_to_second_brain'] += 1
            added_notes.append(f"{title} ({template_type})")

    # ── Update monthly notes with journal entries ───────────────────────
    month_note_map = {
        'Jan': 'Jan.md', 'Feb': 'Feb.md', 'Mar': 'Mar.md',
        'Apr': 'Apr.md', 'May': 'May.md', 'Jun': 'Jun.md',
        'Jul': 'Jul.md', 'Aug': 'Aug.md', 'Sep': 'Sep.md',
        'Oct': 'Oct.md', 'Nov': 'Nov.md', 'Dec': 'Dec.md',
    }

    for month_abbrev, entries in monthly_entries.items():
        month_file = os.path.join(SECOND_BRAIN, month_note_map.get(month_abbrev, f'{month_abbrev}.md'))
        if not os.path.exists(month_file):
            print(f"  WARNING: {month_file} does not exist, creating it")
            with open(month_file, 'w', encoding='utf-8') as f:
                f.write(f"[[🎯aHome HUB]] ✱ [[Journal hub]]\n[[Q1]] | [[Q2]] | [[Q3]] | [[Q4]]\n\n---\n\n")

        with open(month_file, 'r', encoding='utf-8') as f:
            existing_content = f.read()

        # Group entries by year
        by_year = {}
        for e in entries:
            yr = e['year']
            if yr not in by_year:
                by_year[yr] = []
            by_year[yr].append(e)

        # Add entries to the monthly note
        additions = []
        for yr in sorted(by_year.keys(), reverse=True):
            year_entries = sorted(by_year[yr], key=lambda x: x['day'])
            # Check if year header already exists
            year_header = f"# {yr}"
            if year_header not in existing_content:
                additions.append(f"\n{year_header}")
            header_tag = f"## Forever Notes Import ({yr})"
            if header_tag not in existing_content:
                additions.append(header_tag)
            for e in year_entries:
                if e['has_long_content']:
                    # Long content → create a separate note and link
                    note_title = f"Journal {e['title']}"
                    safe_name = safe_filename(note_title) + ".md"
                    if safe_name.lower() not in existing:
                        note_content = template_permanent(
                            note_title, e['full_body'],
                            tags=['journal', 'forever-notes'],
                            hub=f"[[{month_abbrev}]]"
                        )
                        dest = os.path.join(SECOND_BRAIN, safe_name)
                        with open(dest, 'w', encoding='utf-8') as f:
                            f.write(note_content)
                        existing.add(safe_name.lower())
                        stats['added_to_second_brain'] += 1
                    additions.append(f"- **Day {e['day']}**: [[{note_title}]]")
                else:
                    # Short content → inline
                    additions.append(f"- **Day {e['day']}**: {e['content']}")

        if additions:
            with open(month_file, 'a', encoding='utf-8') as f:
                f.write('\n' + '\n'.join(additions) + '\n')

    # ── Print report ────────────────────────────────────────────────────
    print("\n" + "="*60)
    print("INTEGRATION COMPLETE")
    print("="*60)
    print(f"\nAdded to Second Brain: {stats['added_to_second_brain']}")
    print(f"Journal entries merged: {stats['journal_entries_merged']}")
    print(f"Skipped (empty/no content): {stats['skipped_empty']}")
    print(f"Skipped (duplicate title): {stats['skipped_duplicate']}")
    print(f"Skipped (whiteboard): {stats['skipped_whiteboard']}")
    print(f"Errors: {stats['errors']}")

    if odd_notes:
        print(f"\n⚠️  ODD NOTES ({len(odd_notes)}) — may need your attention:")
        for note in odd_notes:
            print(f"  - {note}")

    # Write a report file
    report_path = os.path.join(TEMP_ROOT, "📋 Integration Report.md")
    with open(report_path, 'w', encoding='utf-8') as f:
        f.write("---\ntags:\n  - apple-notes-import\n  - integration-report\n---\n\n")
        f.write("# Apple Notes → Second Brain Integration Report\n\n")
        f.write(f"Run: {datetime.now().strftime('%Y-%m-%d %H:%M')}\n\n")
        f.write("## Stats\n\n")
        f.write(f"| Metric | Count |\n|--------|-------|\n")
        for k, v in stats.items():
            f.write(f"| {k.replace('_', ' ').title()} | {v} |\n")

        if odd_notes:
            f.write(f"\n## Odd Notes (need review)\n\n")
            for note in odd_notes:
                f.write(f"- {note}\n")

        if skipped_notes:
            f.write(f"\n## Skipped Notes ({len(skipped_notes)})\n\n")
            for note in skipped_notes[:50]:
                f.write(f"- {note}\n")
            if len(skipped_notes) > 50:
                f.write(f"- ... and {len(skipped_notes) - 50} more\n")

        f.write(f"\n## Added Notes ({len(added_notes)})\n\n")
        for note in added_notes:
            f.write(f"- {note}\n")

    print(f"\nFull report: {report_path}")

if __name__ == "__main__":
    process_all()
