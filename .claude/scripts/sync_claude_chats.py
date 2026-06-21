#!/usr/bin/env python3
"""
sync_claude_chats.py
Syncs claude.ai conversations into the Obsidian vault as markdown notes.
Tracks already-saved conversations via .sync_manifest.json to only process new/updated ones.

Note: Close Chrome before running — Playwright needs exclusive access to the profile.
If claude.ai changes its frontend, update the API URL patterns in get_conversations() and get_full_conversation().
Reference: Open Brain > Claude Chats sync workflow
"""

import asyncio
import json
import re
import sys
from datetime import datetime
from pathlib import Path

VAULT_ROOT = Path(r"C:\Users\<YOUR_WINDOWS_USER>\Documents\Obsidian\YourVault\Second Brain (pc)")
CHATS_DIR = VAULT_ROOT / "6. AI" / "Claude Chats"
MANIFEST_FILE = CHATS_DIR / ".sync_manifest.json"
CHROME_PROFILE = r"C:\Users\<YOUR_WINDOWS_USER>\AppData\Local\Google\Chrome\User Data"
PLAYWRIGHT_PROFILE = VAULT_ROOT / ".claude" / "playwright-profile"


def load_manifest() -> dict:
    if MANIFEST_FILE.exists():
        return json.loads(MANIFEST_FILE.read_text(encoding="utf-8"))
    return {}


def save_manifest(manifest: dict):
    MANIFEST_FILE.write_text(json.dumps(manifest, indent=2), encoding="utf-8")


def safe_filename(title: str) -> str:
    safe = re.sub(r'[<>:"/\\|?*\n\r\t]', "", title).strip().strip(".")
    return safe[:80] if safe else "Untitled"


def extract_text(content) -> str:
    """Handle both string content and list-of-blocks content from claude.ai API."""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if not isinstance(block, dict):
                continue
            btype = block.get("type", "")
            if btype == "text":
                parts.append(block.get("text", ""))
            elif btype == "tool_use":
                parts.append(f"*[Tool: {block.get('name', 'unknown')}]*")
            elif btype == "tool_result":
                parts.append("*[Tool result]*")
            elif btype == "thinking":
                parts.append(f"> *[Thinking: {block.get('thinking', '')[:200]}...]*")
        return "\n\n".join(p for p in parts if p)
    return ""


def format_markdown(conv: dict) -> str:
    title = conv.get("name") or "Untitled"
    uuid = conv.get("uuid", "")
    created = (conv.get("created_at") or "")[:10] or datetime.now().strftime("%Y-%m-%d")
    updated = (conv.get("updated_at") or "")[:10] or created
    messages = conv.get("chat_messages", [])

    lines = [
        "---",
        f'title: "{title.replace(chr(34), chr(39))}"',
        f"date: {created}",
        f"updated: {updated}",
        f"uuid: {uuid}",
        "tags: [ai-chats, claude]",
        "source: claude",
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

    for msg in messages:
        role = msg.get("role", "unknown")
        text = extract_text(msg.get("content", ""))
        if not text.strip():
            continue
        header = "### Human" if role == "human" else "### Claude"
        lines += [header, "", text, ""]

    return "\n".join(lines)


async def get_conversations(page) -> list:
    """Load claude.ai and intercept the conversation list API response."""
    results = []

    async def on_response(response):
        url = response.url
        if (
            "chat_conversations" in url
            and response.status == 200
            and "?" in url  # list endpoint has query params, detail endpoint does not
        ):
            try:
                data = await response.json()
                if isinstance(data, list):
                    results.extend(data)
            except Exception:
                pass

    page.on("response", on_response)
    try:
        await page.goto("https://claude.ai/chats", wait_until="networkidle", timeout=30_000)
    except Exception:
        await page.goto("https://claude.ai", wait_until="networkidle", timeout=30_000)
    await page.wait_for_timeout(2000)
    page.remove_listener("response", on_response)
    return results


async def get_full_conversation(page, uuid: str) -> dict | None:
    """Navigate to a specific chat and intercept its full API payload."""
    result = None

    async def on_response(response):
        nonlocal result
        url = response.url
        if uuid in url and "chat_conversations" in url and response.status == 200:
            try:
                data = await response.json()
                if isinstance(data, dict) and "chat_messages" in data:
                    result = data
            except Exception:
                pass

    page.on("response", on_response)
    try:
        await page.goto(f"https://claude.ai/chat/{uuid}", wait_until="networkidle", timeout=30_000)
        await page.wait_for_timeout(1500)
    except Exception:
        pass
    page.remove_listener("response", on_response)
    return result


async def main():
    # Ensure playwright is available
    try:
        from playwright.async_api import async_playwright
    except ImportError:
        import subprocess
        print("Installing playwright...")
        subprocess.run([sys.executable, "-m", "pip", "install", "playwright"], check=True)
        subprocess.run([sys.executable, "-m", "playwright", "install", "chromium"], check=True)
        from playwright.async_api import async_playwright

    CHATS_DIR.mkdir(parents=True, exist_ok=True)
    manifest = load_manifest()

    PLAYWRIGHT_PROFILE.mkdir(parents=True, exist_ok=True)
    print("Launching browser with dedicated Playwright profile...")

    async with async_playwright() as p:
        # Use bundled Chromium for stability across machine/browser policies.
        context = await p.chromium.launch_persistent_context(
            user_data_dir=str(PLAYWRIGHT_PROFILE),
            headless=False,
            args=["--no-first-run", "--no-default-browser-check"],
        )
        page = await context.new_page()

        print("Loading claude.ai conversation list...")
        conversations = await get_conversations(page)

        if not conversations:
            print(
                "No conversations found via API intercept.\n"
                "Make sure you are logged into claude.ai and Chrome is fully closed before running."
            )
            await context.close()
            return

        print(f"Found {len(conversations)} conversations. Checking for new/updated...")

        new_count = 0
        updated_count = 0
        error_count = 0

        for conv in conversations:
            uuid = conv.get("uuid", "")
            title = conv.get("name") or "Untitled"
            updated_at = conv.get("updated_at", "")

            saved = manifest.get(uuid, {})

            if saved.get("updated_at") == updated_at:
                continue  # already up to date

            print(f"  {'NEW' if uuid not in manifest else 'UPD'}: {title[:60]}")

            full_conv = await get_full_conversation(page, uuid)

            if not full_conv:
                print(f"  Could not load conversation: {title[:60]}")
                error_count += 1
                continue

            md = format_markdown(full_conv)

            date_str = (conv.get("created_at") or "")[:10] or datetime.now().strftime("%Y-%m-%d")
            filename = f"{date_str} — {safe_filename(title)}.md"

            # If conversation was previously saved under a different filename, use that path
            if saved.get("file"):
                filepath = CHATS_DIR / saved["file"]
            else:
                filepath = CHATS_DIR / filename

            filepath.write_text(md, encoding="utf-8")

            is_new = uuid not in manifest
            manifest[uuid] = {
                "updated_at": updated_at,
                "file": filepath.name,
                "title": title,
            }
            save_manifest(manifest)

            if is_new:
                new_count += 1
            else:
                updated_count += 1

            await asyncio.sleep(0.4)

        await context.close()

    skipped = len(conversations) - new_count - updated_count - error_count
    print(
        f"\nSync complete — {new_count} new | {updated_count} updated | {skipped} unchanged | {error_count} errors"
    )
    return new_count, updated_count, error_count


if __name__ == "__main__":
    asyncio.run(main())
