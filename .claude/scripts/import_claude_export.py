#!/usr/bin/env python3
"""
import_claude_export.py
Import Claude official export JSON (conversations.json) into Obsidian markdown notes.

Usage:
  python import_claude_export.py --input "C:\\path\\to\\conversations.json"
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime
from pathlib import Path
from typing import Any

VAULT_ROOT = Path(r"C:\Users\<YOUR_WINDOWS_USER>\Documents\Obsidian\YourVault\Second Brain (pc)")
DEFAULT_INPUT = Path.home() / "Downloads" / "conversations.json"
OUTPUT_DIR = VAULT_ROOT / "6. AI" / "Claude Chats"
MANIFEST_FILE = OUTPUT_DIR / ".official_export_manifest.json"


def load_json(path: Path) -> list[dict[str, Any]]:
    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        raise ValueError(f"Could not parse JSON from {path}: {exc}") from exc

    if isinstance(raw, list):
        return [item for item in raw if isinstance(item, dict)]
    if isinstance(raw, dict) and isinstance(raw.get("conversations"), list):
        return [item for item in raw["conversations"] if isinstance(item, dict)]
    raise ValueError("Expected either a top-level list or {'conversations': [...]} JSON format.")


def load_manifest() -> dict[str, dict[str, str]]:
    if not MANIFEST_FILE.exists():
        return {}
    try:
        data = json.loads(MANIFEST_FILE.read_text(encoding="utf-8"))
        if isinstance(data, dict):
            return {
                str(key): value
                for key, value in data.items()
                if isinstance(value, dict)
            }
    except Exception:
        pass
    return {}


def save_manifest(manifest: dict[str, dict[str, str]]) -> None:
    MANIFEST_FILE.write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )


def safe_filename(title: str) -> str:
    cleaned = re.sub(r'[<>:"/\\|?*\n\r\t]', "", title).strip().strip(".")
    return (cleaned or "Untitled")[:100]


def date_part(value: Any) -> str:
    if isinstance(value, str) and len(value) >= 10:
        return value[:10]
    return datetime.now().strftime("%Y-%m-%d")


def extract_text(content: Any) -> str:
    if isinstance(content, str):
        return content

    if isinstance(content, list):
        pieces: list[str] = []
        for block in content:
            if not isinstance(block, dict):
                continue
            btype = block.get("type")
            if btype == "text":
                pieces.append(str(block.get("text", "")))
            elif btype == "thinking":
                thinking = str(block.get("thinking", "")).strip()
                if thinking:
                    pieces.append(f"> *[Thinking]* {thinking[:400]}")
            elif btype == "tool_use":
                name = str(block.get("name", "tool"))
                pieces.append(f"*[Tool call: {name}]*")
            elif btype == "tool_result":
                pieces.append("*[Tool result]*")
        return "\n\n".join(piece for piece in pieces if piece.strip())

    return ""


def message_role(message: dict[str, Any]) -> str:
    role = str(message.get("role") or message.get("sender") or "").lower()
    if role in {"human", "user"}:
        return "Human"
    return "Claude"


def collect_messages(conv: dict[str, Any]) -> list[dict[str, Any]]:
    messages = conv.get("chat_messages")
    if not isinstance(messages, list):
        return []
    return [msg for msg in messages if isinstance(msg, dict)]


def format_markdown(conv: dict[str, Any]) -> str:
    title = str(conv.get("name") or "Untitled")
    uuid = str(conv.get("uuid") or "")
    created = date_part(conv.get("created_at"))
    updated = date_part(conv.get("updated_at"))
    lines = [
        "---",
        f'title: "{title.replace(chr(34), chr(39))}"',
        f"date: {created}",
        f"updated: {updated}",
        f"uuid: {uuid}",
        "tags: [ai-chats, claude, official-export]",
        "source: claude-export-json",
        "summary: ",
        "---",
        "",
        f"# {title}",
        "",
        f"← [[claude]] | [[{created}]]",
        "",
        "---",
        "",
        "## Transcript",
        "",
    ]

    for msg in collect_messages(conv):
        body = extract_text(msg.get("content"))
        if not body.strip():
            fallback = str(msg.get("text", "")).strip()
            body = fallback
        if not body.strip():
            continue
        lines.extend([f"### {message_role(msg)}", "", body, ""])

    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Import Claude official export conversations.json into Obsidian markdown files."
    )
    parser.add_argument(
        "--input",
        type=Path,
        default=DEFAULT_INPUT,
        help="Path to Claude export JSON (default: ~/Downloads/conversations.json)",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=OUTPUT_DIR,
        help="Output folder for markdown files (default: Claude Chats in the vault)",
    )
    args = parser.parse_args()

    input_path = args.input.expanduser().resolve()
    output_dir = args.output_dir.expanduser().resolve()

    if not input_path.exists():
        print(f"Input file not found: {input_path}")
        print("Export from claude.ai settings first, then rerun with --input if needed.")
        return 1

    output_dir.mkdir(parents=True, exist_ok=True)
    global MANIFEST_FILE
    MANIFEST_FILE = output_dir / ".official_export_manifest.json"
    manifest = load_manifest()

    conversations = load_json(input_path)
    if not conversations:
        print("No conversations found in export file.")
        return 1

    new_count = 0
    updated_count = 0
    unchanged_count = 0

    for conv in conversations:
        uuid = str(conv.get("uuid") or "")
        if not uuid:
            continue
        updated_at = str(conv.get("updated_at") or "")
        title = str(conv.get("name") or "Untitled")
        created = date_part(conv.get("created_at"))
        saved = manifest.get(uuid, {})

        if saved.get("updated_at") == updated_at and saved.get("file"):
            unchanged_count += 1
            continue

        filename = saved.get("file") or f"{created} — {safe_filename(title)}.md"
        target = output_dir / filename
        target.write_text(format_markdown(conv), encoding="utf-8")

        is_new = uuid not in manifest
        manifest[uuid] = {
            "updated_at": updated_at,
            "file": target.name,
            "title": title,
        }
        if is_new:
            new_count += 1
        else:
            updated_count += 1

    save_manifest(manifest)
    print(
        "Import complete - "
        f"{new_count} new | {updated_count} updated | {unchanged_count} unchanged "
        f"from {input_path.name}"
    )
    output_text = f"Output folder: {output_dir}"
    try:
        print(output_text)
    except UnicodeEncodeError:
        # Windows terminals may still default to cp1252 and fail on emoji paths.
        print(output_text.encode("ascii", errors="replace").decode("ascii"))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except ValueError as exc:
        print(str(exc))
        raise SystemExit(1)
