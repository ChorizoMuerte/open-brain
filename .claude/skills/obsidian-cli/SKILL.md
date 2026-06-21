---
name: obsidian-cli
description: Interact with a running Obsidian instance via the Obsidian CLI. Use when the user wants to open notes, read vault content, manage daily notes, reload plugins, or interact with Obsidian programmatically.
---

# Obsidian CLI Skill

Source: https://github.com/kepano/obsidian-skills

## Usage

Parameters use `=` syntax with quoted values for spaces. Omit `file=` or `path=` to target the active file.

```bash
obsidian <command> [options]
obsidian <command> file=<wikilink-name>
obsidian <command> path=<vault-root-relative-path>
```

## Common Commands

```bash
# Notes
obsidian note:read file=<name>
obsidian note:create file=<name>
obsidian note:append file=<name>

# Search
obsidian search query=<terms> limit=20

# Daily notes
obsidian daily:open
obsidian daily:read
obsidian daily:append

# Properties
obsidian property:set file=<name> key=<key> value=<value>

# Tags & tasks
obsidian tags:list
obsidian tasks:list

# Backlinks
obsidian backlinks:list file=<name>

# Help
obsidian help
```

## Plugin Development Workflow

```bash
obsidian plugin:reload id=<plugin-id>   # Reload after changes
obsidian dev:errors                      # Check for errors
obsidian dev:screenshot                  # Verify visual changes
obsidian dev:console                     # Review console output
```

## Flags

- `--copy` — copies output to clipboard
- `silent` — prevents files from opening in Obsidian

## Notes

- Requires a running Obsidian instance with the local REST API or CLI plugin enabled
- `file=` uses wikilink-style names; `path=` uses vault-root-relative paths
