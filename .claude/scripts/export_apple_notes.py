#!/usr/bin/env python3
"""
Apple Notes → Obsidian Exporter
Routes notes into the correct temp folder based on their Apple Notes folder.
Journal entries are detected and queued for the Forever Notes monthly structure.
"""

import subprocess
import os
import re
import sys
from datetime import datetime
from pathlib import Path

# ── Config ──────────────────────────────────────────────────────────────────
_SB = Path(__file__).resolve().parents[2]
TEMP_ROOT = str(_SB / "00. Inbox" / "📱 Apple Notes Import")

# Routing map: Apple Notes folder name → relative path inside TEMP_ROOT
FOLDER_ROUTES = {
    # PARA
    "1. Projects":      "PARA/1. Projects",
    "2. Areas":         "PARA/2. Areas",
    "3. Resources":     "PARA/3. Resources",
    "4. Archive":       "PARA/4. Archive",
    # Forever Notes ✱
    "✱ Books":          "✱ Forever Notes/✱ Books",
    "✱ Coaching":       "✱ Forever Notes/✱ Coaching",
    "✱ Health":         "✱ Forever Notes/✱ Health",
    "✱ Meeting notes":  "✱ Forever Notes/✱ Meeting Notes",
    "✱ People":         "✱ Forever Notes/✱ People",
    "✱ Projects":       "✱ Forever Notes/✱ Projects",
    "✱ Recipes":        "✱ Forever Notes/✱ Recipes",
    "✱ Whiteboards":    "✱ Forever Notes/✱ Whiteboards",
    # Journal
    "journal":          "Journal",
    # Sort queue (user explicitly put these here to be sorted)
    "Sort":             "Review",
    # Everything else lands in Misc or Unsorted
}

# Keywords that suggest a note is a journal/diary entry
JOURNAL_KEYWORDS = [
    r'\btoday\b', r'\btonight\b', r'\bthis morning\b', r'\bthis evening\b',
    r'\bi feel\b', r'\bi felt\b', r'\bi am feeling\b', r'\bi\'m feeling\b',
    r'\bi\'ve been\b', r'\bi have been\b', r'\bmy day\b', r'\bdear diary\b',
    r'\bjournal\b', r'\breflect', r'\bgrateful for\b', r'\bthankful\b',
    r'\bi woke up\b', r'\bi went to\b', r'\bwe went\b', r'\byesterday\b',
]

# Keywords that suggest a brain dump
BRAINDUMP_KEYWORDS = [
    r'\bbrain dump\b', r'\brandom thoughts\b', r'\bdump\b', r'\bthoughts on\b',
    r'\bideas for\b', r'\bneed to\b', r'\bshould\b', r'\bwant to\b',
]

# Folders that go directly to "Notes" (the 612-note default folder) → Unsorted
UNSORTED_FOLDERS = {"Notes", "Archive", "ai"}

def sanitize_filename(name: str) -> str:
    """Remove characters illegal in macOS filenames, truncate to 200 chars."""
    name = re.sub(r'[/\\:*?"<>|]', '-', name)
    name = re.sub(r'\s+', ' ', name).strip()
    name = name[:200]
    return name or "Untitled"

def detect_note_type(title: str, body: str) -> str:
    """Heuristic: return 'journal', 'braindump', or 'note'."""
    combined = (title + " " + body).lower()
    # Date-titled notes (e.g. "March 15 2024", "2024-03-15")
    if re.search(r'\b(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)\w*\s+\d{1,2}', combined):
        return 'journal'
    if re.search(r'\b\d{4}[-/]\d{2}[-/]\d{2}\b', title):
        return 'journal'
    journal_hits = sum(1 for kw in JOURNAL_KEYWORDS if re.search(kw, combined))
    dump_hits = sum(1 for kw in BRAINDUMP_KEYWORDS if re.search(kw, combined))
    if journal_hits >= 2:
        return 'journal'
    if dump_hits >= 2:
        return 'braindump'
    return 'note'

def build_frontmatter(title: str, folder: str, created: str, modified: str, note_type: str) -> str:
    tags = ["apple-notes-import"]
    if note_type == 'journal':
        tags.append("journal")
    elif note_type == 'braindump':
        tags.append("brain-dump")
    tags.append(f"source/{folder.lower().replace(' ', '-').replace('✱', 'forever')}")
    tag_lines = "\n".join(f"  - {t}" for t in tags)
    return f"""---
tags:
{tag_lines}
source: Apple Notes
apple_folder: "{folder}"
created: {created}
updated: {modified}
---

"""

def get_dest_folder(folder_name: str, note_type: str) -> str:
    """Return the destination subfolder path relative to TEMP_ROOT."""
    if folder_name in FOLDER_ROUTES:
        return os.path.join(TEMP_ROOT, FOLDER_ROUTES[folder_name])
    if folder_name in UNSORTED_FOLDERS:
        return os.path.join(TEMP_ROOT, "Unsorted")
    # Heuristic override: if note type is journal, put in Journal
    if note_type == 'journal':
        return os.path.join(TEMP_ROOT, "Journal")
    if note_type == 'braindump':
        return os.path.join(TEMP_ROOT, "Brain Dumps")
    # Everything else → Misc subfolder named after the Apple Notes folder
    safe = sanitize_filename(folder_name)
    dest = os.path.join(TEMP_ROOT, "Misc", safe)
    os.makedirs(dest, exist_ok=True)
    return dest

def export_notes_from_folder(folder_name: str) -> list[dict]:
    """Use osascript to get all notes from a named folder. Returns list of dicts."""
    script = f'''
tell application "Notes"
    set output to ""
    repeat with f in every folder
        if name of f is "{folder_name}" then
            repeat with n in every note of f
                set t to name of n
                set b to plaintext of n
                set cd to (creation date of n) as string
                set md to (modification date of n) as String
                -- Use a rare delimiter
                set output to output & "|||NOTE_START|||" & t & "|||CREATED|||" & cd & "|||MODIFIED|||" & md & "|||BODY|||" & b & "|||NOTE_END|||"
            end repeat
        end if
    end repeat
    return output
end tell
'''
    result = subprocess.run(["osascript", "-e", script],
                            capture_output=True, text=True, timeout=120)
    if result.returncode != 0:
        print(f"  ERROR reading folder '{folder_name}': {result.stderr.strip()}", file=sys.stderr)
        return []

    notes = []
    raw = result.stdout.strip()
    for chunk in raw.split("|||NOTE_START|||"):
        if "|||CREATED|||" not in chunk:
            continue
        try:
            title_part, rest = chunk.split("|||CREATED|||", 1)
            created_part, rest = rest.split("|||MODIFIED|||", 1)
            modified_part, body_part = rest.split("|||BODY|||", 1)
            body_part = body_part.replace("|||NOTE_END|||", "").strip()
            notes.append({
                "title": title_part.strip(),
                "created": created_part.strip(),
                "modified": modified_part.strip(),
                "body": body_part,
            })
        except Exception as e:
            print(f"  Parse error in chunk: {e}", file=sys.stderr)
    return notes

def write_note(note: dict, folder_name: str) -> str:
    """Write a single note to disk. Returns the file path written."""
    title = note["title"] or "Untitled"
    note_type = detect_note_type(title, note["body"])
    dest_dir = get_dest_folder(folder_name, note_type)
    os.makedirs(dest_dir, exist_ok=True)

    filename = sanitize_filename(title) + ".md"
    filepath = os.path.join(dest_dir, filename)

    # If file already exists, append a counter
    if os.path.exists(filepath):
        base = sanitize_filename(title)
        counter = 1
        while os.path.exists(filepath):
            filename = f"{base} ({counter}).md"
            filepath = os.path.join(dest_dir, filename)
            counter += 1

    frontmatter = build_frontmatter(title, folder_name, note["created"], note["modified"], note_type)
    content = f"{frontmatter}# {title}\n\n{note['body']}\n"

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)
    return filepath

def get_all_folder_names() -> list[str]:
    """Return all non-empty folder names from Apple Notes."""
    script = '''
tell application "Notes"
    set output to ""
    repeat with f in every folder
        if (count of every note of f) > 0 then
            set output to output & name of f & "|||"
        end if
    end repeat
    return output
end tell
'''
    result = subprocess.run(["osascript", "-e", script],
                            capture_output=True, text=True, timeout=30)
    if result.returncode != 0:
        print(f"ERROR listing folders: {result.stderr}", file=sys.stderr)
        return []
    return [f for f in result.stdout.strip().split("|||") if f.strip()]

def main():
    print("=== Apple Notes → Obsidian Export ===")
    print(f"Output: {TEMP_ROOT}\n")

    folders = get_all_folder_names()
    print(f"Found {len(folders)} non-empty folders in Apple Notes\n")

    total_written = 0
    stats = {}

    for folder_name in folders:
        print(f"Exporting: '{folder_name}'")
        notes = export_notes_from_folder(folder_name)
        folder_count = 0
        for note in notes:
            try:
                path = write_note(note, folder_name)
                folder_count += 1
            except Exception as e:
                print(f"  SKIP '{note.get('title', '?')}': {e}", file=sys.stderr)
        stats[folder_name] = folder_count
        total_written += folder_count
        print(f"  → {folder_count} notes written")

    print(f"\n=== Done: {total_written} notes exported ===")
    print("\nBreakdown:")
    for folder, count in sorted(stats.items(), key=lambda x: -x[1]):
        print(f"  {folder}: {count}")

    # Write a summary note in the temp root
    summary_lines = ["---", "tags:", "  - apple-notes-import", "  - import-summary",
                     "---", "", "# Apple Notes Import Summary", "",
                     f"Exported: {datetime.now().strftime('%Y-%m-%d %H:%M')}", "",
                     f"**Total notes:** {total_written}", "",
                     "## Folder Breakdown", ""]
    for folder, count in sorted(stats.items(), key=lambda x: -x[1]):
        summary_lines.append(f"- **{folder}**: {count} notes")
    summary_lines += ["", "## Review Queue", "",
                      "- [ ] Process `Journal/` → merge into Forever Notes monthly notes",
                      "- [ ] Process `Brain Dumps/` → second brain or discard",
                      "- [ ] Process `Review/` (Sort folder) → classify each note",
                      "- [ ] Process `Unsorted/` → triage ~612 default Notes",
                      "- [ ] Process `✱ Forever Notes/` → merge with existing Obsidian notes"]
    summary = "\n".join(summary_lines)
    summary_path = os.path.join(TEMP_ROOT, "📋 Import Summary.md")
    with open(summary_path, "w", encoding="utf-8") as f:
        f.write(summary)
    print(f"\nSummary note written: {summary_path}")

if __name__ == "__main__":
    main()
