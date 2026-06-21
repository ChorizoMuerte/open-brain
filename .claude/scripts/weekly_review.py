#!/usr/bin/env python3
"""
weekly_review.py — Sunday Weekly Review Scanner
Part of the Open Brain framework (https://github.com/your-fork).

Scans the last 7 daily notes for open tasks, open fixes, unextracted journal
entries, and anything worth turning into a project. Uses Ollama for light
language analysis on freeform text (project ideas, blockers).

Usage:
    python weekly_review.py                           # uses VAULT_ROOT env var
    python weekly_review.py --vault /path/to/vault    # explicit vault path
    python weekly_review.py --no-ollama               # skip Ollama, pure grep
    python weekly_review.py --days 14                 # scan last 14 days instead of 7
    python weekly_review.py --model qwen2.5           # override Ollama model

Output:
    Writes  1. Second Brain/Weekly Review YYYY-MM-DD.md  into the vault.
    Prints a compact summary to the terminal.

Environment:
    VAULT_ROOT     — path to the vault root (the folder containing HANDOFF.md)
    OLLAMA_MODEL   — default Ollama model (overridden by --model)
"""

import argparse
import os
import re
import subprocess
import sys
from datetime import date, timedelta
from pathlib import Path

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

SECOND_BRAIN_FOLDER = "1. \U0001f3af Second Brain\U0001f9e0"  # emoji folder name
DAILY_FOLDER = "0. Daily"
OUTPUT_FOLDER = SECOND_BRAIN_FOLDER

DEFAULT_MODEL = os.environ.get("OLLAMA_MODEL", "llama3.2")
DEFAULT_DAYS = 7

# Tags to scan for (open = no #completed on the same line)
TASK_TAGS = re.compile(r"#(?:task|todo)\b", re.IGNORECASE)
FIX_TAG = re.compile(r"#fix\b", re.IGNORECASE)
JOURNAL_TAG = re.compile(r"#journal\b", re.IGNORECASE)
DREAM_TAG = re.compile(r"#dream-journal\b", re.IGNORECASE)
COMPLETED_TAG = re.compile(r"#completed\b", re.IGNORECASE)

# Lines that are just nav/structure, skip them
NAV_SKIP = re.compile(r"^\s*(?:◀|▶|\[\[|\|#|---|\s*$)")


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def find_vault(explicit: str | None) -> Path:
    if explicit:
        p = Path(explicit)
    elif "VAULT_ROOT" in os.environ:
        p = Path(os.environ["VAULT_ROOT"])
    else:
        # Best-effort: walk up from script location looking for HANDOFF.md
        here = Path(__file__).resolve().parent
        for candidate in [here, here.parent, here.parent.parent]:
            if (candidate / "HANDOFF.md").exists():
                return candidate
        sys.exit(
            "ERROR: Vault not found. Set VAULT_ROOT env var or pass --vault /path/to/vault"
        )
    if not p.exists():
        sys.exit(f"ERROR: Vault path does not exist: {p}")
    return p.resolve()


def get_daily_notes(daily_dir: Path, days: int) -> list[tuple[date, Path]]:
    """Return (date, path) pairs for the last N days, most recent first."""
    today = date.today()
    notes = []
    for i in range(1, days + 1):  # start yesterday — today is still being written
        d = today - timedelta(days=i)
        p = daily_dir / f"{d.strftime('%Y-%m-%d')}.md"
        if p.exists():
            notes.append((d, p))
    return notes


def scan_note(path: Path) -> dict:
    """Scan one daily note for tagged lines. Returns dict of categorised lines."""
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return {"tasks": [], "fixes": [], "journal": [], "dreams": [], "body": ""}

    lines = text.splitlines()
    tasks, fixes, journal, dreams = [], [], [], []
    body_lines = []

    for line in lines:
        stripped = line.strip()
        if not stripped or NAV_SKIP.match(stripped):
            continue
        # Skip lines that are already completed
        if COMPLETED_TAG.search(line):
            continue

        if TASK_TAGS.search(line):
            tasks.append(stripped)
        if FIX_TAG.search(line):
            fixes.append(stripped)
        if JOURNAL_TAG.search(line):
            journal.append(stripped)
        if DREAM_TAG.search(line):
            dreams.append(stripped)

        # Collect freeform body text for Ollama analysis (skip frontmatter/nav)
        if len(stripped) > 20 and not stripped.startswith(("---", "#", ">", "```")):
            body_lines.append(stripped)

    return {
        "tasks": tasks,
        "fixes": fixes,
        "journal": journal,
        "dreams": dreams,
        "body": "\n".join(body_lines[:40]),  # cap at 40 lines to keep Ollama prompt small
    }


# ---------------------------------------------------------------------------
# Ollama analysis
# ---------------------------------------------------------------------------

OLLAMA_PROMPT = """\
You are reviewing journal/note entries from someone's personal Second Brain.
Identify:
1. Any ideas or intentions that should become a project (has steps, a goal, \
or a timeline — not just a vague thought)
2. Any mentions of things being blocked, delayed, waiting on someone, or stalled

Be concise. Format exactly as:

PROJECT IDEAS:
- [idea] (one line each, or "None")

BLOCKERS / DELAYS:
- [item] (one line each, or "None")

ENTRIES TO REVIEW:
"""


def ollama_analyze(body_chunks: list[str], model: str) -> str:
    """Run Ollama on freeform journal text to flag projects and blockers."""
    if not body_chunks:
        return ""
    combined = "\n---\n".join(body_chunks)
    full_prompt = OLLAMA_PROMPT + combined
    try:
        result = subprocess.run(
            ["ollama", "run", model],
            input=full_prompt,
            capture_output=True,
            text=True,
            timeout=120,
            encoding="utf-8",
        )
        if result.returncode == 0:
            return result.stdout.strip()
        return f"(Ollama error: {result.stderr.strip()[:200]})"
    except FileNotFoundError:
        return "(Ollama not found — install from ollama.com or pass --no-ollama)"
    except subprocess.TimeoutExpired:
        return "(Ollama timed out — try a smaller model with --model)"


# ---------------------------------------------------------------------------
# Report generation
# ---------------------------------------------------------------------------

def build_report(
    scan_results: list[tuple[date, dict]],
    ollama_output: str,
    days_covered: int,
) -> str:
    today = date.today()
    start = today - timedelta(days=days_covered)

    sections = []
    sections.append(f"---")
    sections.append(f"date: {today.isoformat()}")
    sections.append(f"tags: [weekly-review, review]")
    sections.append(f"---")
    sections.append(f"")
    sections.append(f"# Weekly Review — {today.strftime('%d %B %Y')}")
    sections.append(f"")
    sections.append(
        f"> Scan: [[{start.strftime('%Y-%m-%d')}]] → [[{(today - timedelta(days=1)).strftime('%Y-%m-%d')}]]  "
    )
    sections.append(f"> Generated by `weekly_review.py`")
    sections.append(f"")

    # Open Tasks
    sections.append(f"## Open Tasks")
    any_tasks = False
    for d, scan in scan_results:
        for line in scan["tasks"]:
            sections.append(f"- {line}  ← [[{d.strftime('%Y-%m-%d')}]]")
            any_tasks = True
    if not any_tasks:
        sections.append("- None found")
    sections.append("")

    # Open Fixes
    sections.append(f"## Open Fixes")
    any_fixes = False
    for d, scan in scan_results:
        for line in scan["fixes"]:
            sections.append(f"- {line}  ← [[{d.strftime('%Y-%m-%d')}]]")
            any_fixes = True
    if not any_fixes:
        sections.append("- None found")
    sections.append("")

    # Unextracted journal
    sections.append(f"## Needs Extraction — Journal")
    any_j = False
    for d, scan in scan_results:
        for line in scan["journal"]:
            sections.append(f"- {line}  ← [[{d.strftime('%Y-%m-%d')}]]")
            any_j = True
    if not any_j:
        sections.append("- None found")
    sections.append("")

    # Unextracted dream journal
    sections.append(f"## Needs Extraction — Dream Journal")
    any_dj = False
    for d, scan in scan_results:
        for line in scan["dreams"]:
            sections.append(f"- {line}  ← [[{d.strftime('%Y-%m-%d')}]]")
            any_dj = True
    if not any_dj:
        sections.append("- None found")
    sections.append("")

    # Ollama analysis
    sections.append(f"## Possible Projects / Blockers")
    if ollama_output:
        sections.append(ollama_output)
    else:
        sections.append("_(Ollama analysis skipped)_")
    sections.append("")

    return "\n".join(sections)


def terminal_summary(scan_results: list[tuple[date, dict]], ollama_output: str) -> str:
    task_count = sum(len(s["tasks"]) for _, s in scan_results)
    fix_count = sum(len(s["fixes"]) for _, s in scan_results)
    journal_count = sum(len(s["journal"]) for _, s in scan_results)
    dream_count = sum(len(s["dreams"]) for _, s in scan_results)
    days_with_notes = len(scan_results)

    lines = [
        f"",
        f"  Weekly Review complete — scanned {days_with_notes} daily notes",
        f"  Open tasks:   {task_count}",
        f"  Open fixes:   {fix_count}",
        f"  Journal tags (unextracted): {journal_count}",
        f"  Dream tags (unextracted):   {dream_count}",
    ]
    if ollama_output and "None" not in ollama_output[:50]:
        lines.append(f"  Ollama flagged potential projects/blockers — see report")
    lines.append("")
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    # Ensure UTF-8 output on Windows terminals
    if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
        try:
            sys.stdout.reconfigure(encoding="utf-8")
        except AttributeError:
            pass  # Python < 3.7

    parser = argparse.ArgumentParser(description="Sunday Weekly Review Scanner")
    parser.add_argument("--vault", help="Path to vault root (overrides VAULT_ROOT env)")
    parser.add_argument("--days", type=int, default=DEFAULT_DAYS, help="Days to scan (default 7)")
    parser.add_argument("--no-ollama", action="store_true", help="Skip Ollama analysis")
    parser.add_argument("--model", default=DEFAULT_MODEL, help=f"Ollama model (default: {DEFAULT_MODEL})")
    parser.add_argument("--print-only", action="store_true", help="Print report to terminal, don't write note")
    args = parser.parse_args()

    vault = find_vault(args.vault)
    daily_dir = vault / DAILY_FOLDER
    output_dir = vault / OUTPUT_FOLDER

    if not daily_dir.exists():
        sys.exit(f"ERROR: Daily notes folder not found: {daily_dir}")

    print(f"Scanning last {args.days} daily notes in {daily_dir} ...")

    daily_notes = get_daily_notes(daily_dir, args.days)
    if not daily_notes:
        print("No daily notes found for this period.")
        return

    print(f"Found {len(daily_notes)} notes. Scanning tags ...")
    scan_results = [(d, scan_note(p)) for d, p in daily_notes]

    ollama_output = ""
    if not args.no_ollama:
        body_chunks = [s["body"] for _, s in scan_results if s["body"].strip()]
        if body_chunks:
            print(f"Running Ollama ({args.model}) on journal text ...")
            ollama_output = ollama_analyze(body_chunks, args.model)
        else:
            print("No freeform body text found — skipping Ollama.")

    report = build_report(scan_results, ollama_output, args.days)

    if not args.print_only:
        today = date.today()
        output_path = output_dir / f"Weekly Review {today.strftime('%Y-%m-%d')}.md"
        try:
            output_path.write_text(report, encoding="utf-8")
            print(f"Report written to: {output_path.relative_to(vault)}")
        except OSError as e:
            print(f"WARNING: Could not write note ({e}) — printing instead")
            print(report)
    else:
        print(report)

    print(terminal_summary(scan_results, ollama_output))


if __name__ == "__main__":
    main()
