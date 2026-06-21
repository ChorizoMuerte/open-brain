#!/usr/bin/env python3
"""
YouTube URL Processor
Scans recent daily notes + Inbox for bare YouTube URLs,
fetches transcripts, processes with Ollama, saves vault notes.
Usage: python youtube_processor.py [--days 7] [--dry-run]
"""

import os
import re
import sys
import json
import argparse
import datetime
import subprocess
from pathlib import Path

try:
    from youtube_transcript_api import YouTubeTranscriptApi, NoTranscriptFound, TranscriptsDisabled
except ImportError:
    print("ERROR: youtube-transcript-api not installed. Run: pip install youtube-transcript-api")
    sys.exit(1)

# Vault root = parent of `.claude/scripts`. Post-2026-06-12 PARA migration:
# daily notes + misc captures all live in `0. Inbox`; literature notes go to
# `3. Resources`.
VAULT = Path(__file__).resolve().parents[2]
DAILY_DIR = VAULT / "0. Inbox"
INBOX_DIR = VAULT / "0. Inbox"
OUTPUT_DIR = VAULT / "3. Resources"
PROCESSED_LOG = VAULT / ".claude" / "youtube_processed.json"
OLLAMA_MODEL = "qwen3:latest"

# Dated daily-note filenames (YYYY-MM-DD.md) — excluded from the inbox sweep so
# the 500+ historical dailies aren't re-scanned; recent ones come via DAILY_DIR.
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}\.md$")

YOUTUBE_PATTERN = re.compile(
    r"https?://(?:www\.)?(?:youtube\.com/watch\?v=|youtu\.be/)([\w-]{11})"
)


def load_processed():
    if PROCESSED_LOG.exists():
        return json.loads(PROCESSED_LOG.read_text(encoding="utf-8"))
    return {}


def save_processed(data):
    PROCESSED_LOG.write_text(json.dumps(data, indent=2), encoding="utf-8")


def get_recent_daily_notes(days=7):
    today = datetime.date.today()
    notes = []
    for i in range(days):
        date = today - datetime.timedelta(days=i)
        path = DAILY_DIR / f"{date}.md"
        if path.exists():
            notes.append(path)
    return notes


def get_inbox_files():
    if not INBOX_DIR.exists():
        return []
    return [
        f for f in INBOX_DIR.rglob("*.md")
        if "_archive" not in str(f) and not DATE_RE.match(f.name)
    ]


def scan_for_urls(files):
    """Returns list of (video_id, url, source_file, line_number)"""
    found = []
    for filepath in files:
        try:
            lines = filepath.read_text(encoding="utf-8").splitlines()
            for i, line in enumerate(lines, 1):
                for match in YOUTUBE_PATTERN.finditer(line):
                    found.append((match.group(1), match.group(0), filepath, i))
        except Exception:
            continue
    return found


def fetch_transcript(video_id):
    try:
        transcript = YouTubeTranscriptApi.get_transcript(video_id, languages=["en", "en-US"])
        # Combine into readable text, max ~4000 chars for Ollama
        full_text = " ".join(entry["text"] for entry in transcript)
        return full_text[:4000]
    except (NoTranscriptFound, TranscriptsDisabled):
        return None
    except Exception as e:
        return None


def get_video_title(video_id):
    """Try to get title via yt-dlp, fall back to video ID."""
    try:
        result = subprocess.run(
            ["yt-dlp", "--get-title", f"https://youtube.com/watch?v={video_id}"],
            capture_output=True, text=True, timeout=15
        )
        if result.returncode == 0:
            return result.stdout.strip()
    except Exception:
        pass
    return f"YouTube — {video_id}"


def ollama_process(transcript, video_id):
    """Send transcript to Ollama, get structured summary back."""
    prompt = (
        "You are processing a YouTube video transcript for a Second Brain vault. "
        "The vault owner is Rob: he is into parkour, movement, health optimization, AI, "
        "psychedelics research, stoicism, entrepreneurship, and personal knowledge management. "
        "Given this transcript, return ONLY a JSON object with these fields:\n"
        '{"summary": "2-3 sentence summary", '
        '"takeaways": ["point 1", "point 2", "point 3"], '
        '"vault_connections": ["relevant topic or note title"], '
        '"one_liner": "10 words max — what this video is about"}\n\n'
        f"TRANSCRIPT:\n{transcript}"
    )
    try:
        result = subprocess.run(
            ["ollama", "run", OLLAMA_MODEL, "/no_think"],
            input=prompt,
            capture_output=True, text=True, timeout=120
        )
        output = result.stdout.strip()
        # Extract JSON from output
        json_match = re.search(r'\{.*\}', output, re.DOTALL)
        if json_match:
            return json.loads(json_match.group(0))
    except Exception:
        pass
    return None


def save_note(video_id, url, title, ai_data, source_file, dry_run=False):
    today = datetime.date.today().isoformat()
    slug = re.sub(r'[^\w\s-]', '', title)[:50].strip().replace(' ', '-')
    filename = f"📺 {title[:60]}.md"
    # sanitize filename
    filename = re.sub(r'[<>:"/\\|?*]', '', filename)
    note_path = OUTPUT_DIR / filename

    source_link = f"[[{source_file.stem}]]"

    if ai_data:
        takeaways = "\n".join(f"- {t}" for t in ai_data.get("takeaways", []))
        connections = "\n".join(f"- [[{c}]]" for c in ai_data.get("vault_connections", []))
        summary = ai_data.get("summary", "")
    else:
        takeaways = "- (no transcript available)"
        connections = ""
        summary = "(transcript unavailable — add manually)"

    content = f"""---
cssclasses: yt-note
title: "{title}"
source: "{url}"
tags: [literature, youtube]
created: "{today}"
ai-processed: true
---

# {title}

> [!info]- Source
> **URL:** {url}
> **Captured from:** {source_link}
> *Processed by Ollama `{OLLAMA_MODEL}` · {today}*

---

## Summary
{summary}

## Key Takeaways
{takeaways}

## Vault Connections
{connections if connections else "- [[]]"}

---

> [!reaction] Your reaction
>
"""

    if dry_run:
        print(f"  [DRY RUN] Would create: {filename}")
        return str(note_path)

    note_path.write_text(content, encoding="utf-8")
    return str(note_path)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--days", type=int, default=7, help="Days of daily notes to scan")
    parser.add_argument("--dry-run", action="store_true", help="Show what would happen without writing")
    args = parser.parse_args()

    processed = load_processed()
    # Dedupe while preserving order — DAILY_DIR and INBOX_DIR are the same folder
    # post-migration, so recent dailies can appear in both lists.
    files = list(dict.fromkeys(get_recent_daily_notes(args.days) + get_inbox_files()))

    print(f"Scanning {len(files)} files for YouTube URLs...")
    urls = scan_for_urls(files)

    if not urls:
        print("No YouTube URLs found.")
        return

    new_urls = [(vid, url, src, ln) for vid, url, src, ln in urls if vid not in processed]
    print(f"Found {len(urls)} URLs, {len(new_urls)} unprocessed.\n")

    for video_id, url, source_file, line_num in new_urls:
        print(f"Processing: {url} (from {source_file.name}:{line_num})")

        title = get_video_title(video_id)
        print(f"  Title: {title}")

        transcript = fetch_transcript(video_id)
        if transcript:
            print(f"  Transcript: {len(transcript)} chars — sending to Ollama...")
            ai_data = ollama_process(transcript, video_id)
        else:
            print(f"  No transcript available — saving stub note")
            ai_data = None

        note_path = save_note(video_id, url, title, ai_data, source_file, args.dry_run)
        print(f"  Saved: {Path(note_path).name}\n")

        if not args.dry_run:
            processed[video_id] = {
                "url": url,
                "title": title,
                "source": str(source_file),
                "date": datetime.date.today().isoformat()
            }
            save_processed(processed)

    print(f"Done. {len(new_urls)} videos processed.")


if __name__ == "__main__":
    main()
