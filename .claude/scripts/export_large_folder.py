#!/usr/bin/env python3
"""
Batch exporter for large Apple Notes folders (avoids connection timeout).
Fetches notes in chunks of BATCH_SIZE using AppleScript index ranges.
Usage: python3 export_large_folder.py "Folder Name"
"""

import subprocess
import os
import re
import sys
from datetime import datetime
from pathlib import Path

_SB = Path(__file__).resolve().parents[2]
TEMP_ROOT = str(_SB / "00. Inbox" / "📱 Apple Notes Import")
BATCH_SIZE = 10  # notes per AppleScript call (smaller = more reliable)

FOLDER_ROUTES = {
    "Sort":   "Review",
    "Notes":  "Unsorted",
    "shoping": "Misc/shoping",
}

JOURNAL_KEYWORDS = [
    r'\btoday\b', r'\btonight\b', r'\bthis morning\b', r'\bthis evening\b',
    r'\bi feel\b', r'\bi felt\b', r'\bi\'m feeling\b', r'\bi\'ve been\b',
    r'\bmy day\b', r'\bdear diary\b', r'\bjournal\b', r'\breflect',
    r'\bgrateful for\b', r'\bi woke up\b', r'\bi went to\b', r'\byesterday\b',
]

BRAINDUMP_KEYWORDS = [
    r'\bbrain dump\b', r'\brandom thoughts\b', r'\bideas for\b',
]

def sanitize_filename(name: str) -> str:
    name = re.sub(r'[/\\:*?"<>|]', '-', name)
    name = re.sub(r'\s+', ' ', name).strip()
    return name[:200] or "Untitled"

def detect_note_type(title: str, body: str) -> str:
    combined = (title + " " + body).lower()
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

def build_frontmatter(title, folder, created, modified, note_type):
    tags = ["apple-notes-import"]
    if note_type == 'journal':
        tags.append("journal")
    elif note_type == 'braindump':
        tags.append("brain-dump")
    tags.append(f"source/{folder.lower().replace(' ','- ').replace('✱','forever')}")
    tag_lines = "\n".join(f"  - {t}" for t in tags)
    return f"---\ntags:\n{tag_lines}\nsource: Apple Notes\napple_folder: \"{folder}\"\ncreated: {created}\nupdated: {modified}\n---\n\n"

def get_note_count(folder_name: str) -> int:
    script = f'''
tell application "Notes"
    repeat with f in every folder
        if name of f is "{folder_name}" then
            return count of every note of f
        end if
    end repeat
    return 0
end tell
'''
    r = subprocess.run(["osascript", "-e", script], capture_output=True, text=True, timeout=30)
    try:
        return int(r.stdout.strip())
    except:
        return 0

def fetch_batch(folder_name: str, start: int, end: int, retries: int = 3) -> list[dict]:
    """Fetch notes by AppleScript index range (1-based). Uses direct folder tell for speed."""
    script = f'''
tell application "Notes"
    tell folder "{folder_name}"
        set output to ""
        set total to count of notes
        set bStart to {start}
        set bEnd to {end}
        if bEnd > total then set bEnd to total
        repeat with i from bStart to bEnd
            set n to note i
            set t to name of n
            set b to plaintext of n
            set cd to (creation date of n) as string
            set md to (modification date of n) as string
            set output to output & "|||NOTE_START|||" & t & "|||CREATED|||" & cd & "|||MODIFIED|||" & md & "|||BODY|||" & b & "|||NOTE_END|||"
        end repeat
        return output
    end tell
end tell
'''
    for attempt in range(retries):
        r = subprocess.run(["osascript", "-e", script], capture_output=True, text=True, timeout=120)
        if r.returncode == 0:
            break
        err = r.stderr.strip()
        if "-609" in err and attempt < retries - 1:
            # Connection invalid — wait and retry
            import time
            print(f"  Connection error, retrying ({attempt+1}/{retries})...", end=" ", flush=True)
            time.sleep(3)
        else:
            print(f"  Batch {start}-{end} error: {err}", file=sys.stderr)
            return []

    notes = []
    for chunk in r.stdout.strip().split("|||NOTE_START|||"):
        if "|||CREATED|||" not in chunk:
            continue
        try:
            title_part, rest = chunk.split("|||CREATED|||", 1)
            created_part, rest = rest.split("|||MODIFIED|||", 1)
            modified_part, body_part = rest.split("|||BODY|||", 1)
            body_part = body_part.replace("|||NOTE_END|||", "").strip()
            notes.append({"title": title_part.strip(), "created": created_part.strip(),
                          "modified": modified_part.strip(), "body": body_part})
        except Exception as e:
            print(f"  Parse error: {e}", file=sys.stderr)
    return notes

def get_dest_folder(folder_name: str, note_type: str) -> str:
    if note_type == 'journal' and folder_name not in ('✱ Books', '✱ Recipes'):
        return os.path.join(TEMP_ROOT, "Journal")
    if note_type == 'braindump':
        return os.path.join(TEMP_ROOT, "Brain Dumps")
    route = FOLDER_ROUTES.get(folder_name, f"Misc/{sanitize_filename(folder_name)}")
    return os.path.join(TEMP_ROOT, route)

def write_note(note: dict, folder_name: str) -> str:
    title = note["title"] or "Untitled"
    note_type = detect_note_type(title, note["body"])
    dest_dir = get_dest_folder(folder_name, note_type)
    os.makedirs(dest_dir, exist_ok=True)

    filename = sanitize_filename(title) + ".md"
    filepath = os.path.join(dest_dir, filename)
    if os.path.exists(filepath):
        base = sanitize_filename(title)
        counter = 1
        while os.path.exists(filepath):
            filename = f"{base} ({counter}).md"
            filepath = os.path.join(dest_dir, filename)
            counter += 1

    fm = build_frontmatter(title, folder_name, note["created"], note["modified"], note_type)
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(f"{fm}# {title}\n\n{note['body']}\n")
    return filepath

def export_folder(folder_name: str, start_from: int = 1):
    print(f"\n=== Exporting '{folder_name}' (from index {start_from}) ===")
    total = get_note_count(folder_name)
    print(f"Total notes: {total}")
    if total == 0:
        print("No notes found.")
        return

    written = 0
    errors = 0
    for start in range(start_from, total + 1, BATCH_SIZE):
        end = min(start + BATCH_SIZE - 1, total)
        print(f"  Batch {start}-{end}...", end=" ", flush=True)
        notes = fetch_batch(folder_name, start, end)
        batch_written = 0
        for note in notes:
            try:
                write_note(note, folder_name)
                batch_written += 1
            except Exception as e:
                print(f"\n  SKIP '{note.get('title', '?')}': {e}", file=sys.stderr)
                errors += 1
        written += batch_written
        print(f"{batch_written} written")

    print(f"Done: {written} written, {errors} errors")
    return written

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("folder", nargs="?", default=None)
    parser.add_argument("--start", type=int, default=1, help="Start from this note index (1-based)")
    args = parser.parse_args()

    if args.folder is None:
        for folder in ["Sort", "Notes", "shoping"]:
            export_folder(folder, start_from=args.start)
    else:
        export_folder(args.folder, start_from=args.start)
