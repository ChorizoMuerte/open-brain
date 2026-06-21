#!/usr/bin/env python3
"""
Push a single Obsidian markdown note to a Google Drive folder (filesystem mirror).

Requires YAML frontmatter with:
  drive_path: "H:\\My Drive\\...\\Project folder"

Optional:
  drive_export_name: "R- Round 2 Plan.md"   # exact destination filename
If drive_export_name is omitted, picks R- vs A- prefix from drive_path (R Projects vs W Projects),
then uses the note's filename stem.

No Google APIs — relies on Google Drive for Desktop mounting H: (or whatever path you set).

Vault policy: do not use `drive_path` pointing at **“Shared with me”** / third-party shares unless Rob
explicitly chose that target; see `AGENTS.md` (Privacy) and `✱ Drive-Obsidian Sync Protocol` §6.
"""

from __future__ import annotations

import argparse
import re
import shutil
from datetime import datetime, timezone
from pathlib import Path


def split_frontmatter(text: str) -> tuple[str, str]:
    if text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        if end != -1:
            return text[4:end], text[end + 5 :]
    return "", text


def fm_field(fm: str, key: str) -> str | None:
    m = re.search(rf"^{re.escape(key)}:\s*(.+?)\s*$", fm, flags=re.MULTILINE)
    if not m:
        return None
    val = m.group(1).strip()
    if (val.startswith('"') and val.endswith('"')) or (val.startswith("'") and val.endswith("'")):
        val = val[1:-1]
    return val.strip()


def default_export_name(drive_path: str, source: Path) -> str:
    p = drive_path.replace("/", "\\")
    prefix = "R- "
    if re.search(r"[\\/]1\.\s*W\s+Projects", p, re.I):
        prefix = "A- "
    elif re.search(r"[\\/]1\.\s*R\s+Projects", p, re.I):
        prefix = "R- "
    stem = source.stem
    safe = re.sub(r'[<>:"/\\|?*]', "-", stem).strip(" .")
    return f"{prefix}{safe}.md"


def sanitize_filename(name: str) -> str:
    base = name.replace("/", "\\").split("\\")[-1]
    return re.sub(r'[<>:"/\\|?*]', "-", base).strip(" .")


def main() -> None:
    ap = argparse.ArgumentParser(description="Copy one vault .md into a Drive folder from frontmatter.")
    ap.add_argument("--file", required=True, help="Path to the Obsidian markdown file")
    ap.add_argument(
        "--dry-run",
        action="store_true",
        help="Print destination only; do not write",
    )
    args = ap.parse_args()
    src = Path(args.file).resolve()
    if not src.is_file():
        raise SystemExit(f"Not a file: {src}")

    text = src.read_text(encoding="utf-8")
    fm, _body = split_frontmatter(text)
    if not fm:
        raise SystemExit("Missing YAML frontmatter (starts with ---)")

    drive_path = fm_field(fm, "drive_path")
    if not drive_path:
        raise SystemExit("Frontmatter must include drive_path: \"H:\\\\...\\\\Project folder\"")

    folder = Path(drive_path.replace("/", "\\"))
    export_name = fm_field(fm, "drive_export_name")
    if not export_name:
        export_name = default_export_name(drive_path, src)
    export_name = sanitize_filename(export_name)

    dest = folder / export_name
    print(f"Source: {src}")
    print(f"Dest:   {dest}")

    if args.dry_run:
        return

    if not folder.is_dir():
        raise SystemExit(f"drive_path is not a folder (Drive mounted?): {folder}")

    folder.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dest)
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%MZ")
    print(f"OK — copied at {now}")


if __name__ == "__main__":
    main()
