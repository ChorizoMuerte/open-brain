from pathlib import Path


def main() -> int:
    vault_root = Path(r"C:\Users\<YOUR_WINDOWS_USER>\Documents\Obsidian\YourVault\Second Brain (pc)")
    patterns = ["**/*✱*.md", "**/*[Dd]ashboard*.md"]
    matched = []
    seen = set()
    for pattern in patterns:
        for path in vault_root.glob(pattern):
            key = str(path.resolve())
            if key in seen:
                continue
            seen.add(key)
            matched.append(path)

    updated = 0
    skipped = 0
    for path in matched:
        text = path.read_text(encoding="utf-8")
        if not text.startswith("---\n"):
            skipped += 1
            continue
        end = text.find("\n---\n", 4)
        if end == -1:
            skipped += 1
            continue

        frontmatter = text[4:end]
        body = text[end + 5 :]
        lines = frontmatter.splitlines()
        css_idx = -1
        for idx, line in enumerate(lines):
            if line.startswith("cssclasses:"):
                css_idx = idx
                break

        if css_idx == -1:
            insert_at = 0
            for idx, line in enumerate(lines):
                if line.startswith("title:") or line.startswith("date:"):
                    insert_at = idx + 1
            lines.insert(insert_at, "cssclasses: [hide-properties]")
            updated += 1
        else:
            value = lines[css_idx].split(":", 1)[1].strip()
            if "hide-properties" not in value:
                if value.startswith("[") and value.endswith("]"):
                    inner = value[1:-1].strip()
                    lines[css_idx] = (
                        "cssclasses: [" + (inner + ", " if inner else "") + "hide-properties]"
                    )
                elif value:
                    lines[css_idx] = f"cssclasses: [{value}, hide-properties]"
                else:
                    lines[css_idx] = "cssclasses: [hide-properties]"
                updated += 1

        new_text = "---\n" + "\n".join(lines) + "\n---\n" + body
        path.write_text(new_text, encoding="utf-8")

    print(f"Updated {updated} files; skipped {skipped}; total matched {len(matched)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
