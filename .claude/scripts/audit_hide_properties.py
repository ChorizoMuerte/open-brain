"""Audit: frontmatter in active zones with hub / MOC / dashboard but missing hide-properties."""
from __future__ import annotations

import re
from pathlib import Path

VAULT = Path(__file__).resolve().parents[2]  # Second Brain (pc)
ZONES = [
    VAULT / "1. 🎯 Second Brain🧠",
    VAULT / "6. AI",
    VAULT / "5. Settings" / "Templates",
]

NAV = frozenset({"hub", "moc", "dashboard"})


def nav_tags_in_frontmatter(fm: str) -> bool:
    if re.search(r"note_type:\s*MOC\b", fm, re.I):
        return True
    m = re.search(r"^tags:\s*(\[[^\]]+\])", fm, re.MULTILINE)
    if m and m.group(1):
        inside = m.group(1).strip("[]")
        toks = {p.strip().strip("'\"") for p in inside.split(",") if p.strip()}
        if toks & NAV:
            return True
    m2 = re.search(r"^tags:\s*\n((?:[\t ]*-.+\n)+)", fm, re.MULTILINE)
    if m2:
        for line in m2.group(1).splitlines():
            t = re.match(r"^[\t ]*-\s+(.+?)\s*$", line)
            if not t:
                continue
            if t.group(1).strip().strip("'\"") in NAV:
                return True
    return False


def main() -> None:
    for zone in ZONES:
        if not zone.is_dir():
            continue
        for p in sorted(zone.rglob("*.md")):
            text = p.read_text(encoding="utf-8")
            if not text.startswith("---"):
                continue
            parts = text.split("---", 2)
            if len(parts) < 3:
                continue
            fm = parts[1]
            if re.search(
                r"^cssclasses:\s*.*\bhide-properties\b", fm, re.I | re.MULTILINE
            ):
                continue
            if nav_tags_in_frontmatter(fm):
                print(p.as_posix())


if __name__ == "__main__":
    main()
