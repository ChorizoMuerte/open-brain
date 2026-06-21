---
name: obsidian-markdown
description: Create and edit Obsidian Flavored Markdown files with wikilinks, embeds, callouts, and properties. Use when working with .md files in Obsidian, creating internal links, embedding content, or writing frontmatter.
---

# Obsidian Flavored Markdown Skill

Source: https://github.com/kepano/obsidian-skills

## Workflow

1. Add frontmatter properties at file top (YAML)
2. Write content with standard markdown structure
3. Create internal links with `[[wikilinks]]`
4. Embed related content with `![[wikilinks]]`
5. Use callouts for emphasis
6. Verify rendering in Obsidian reading view

## Internal Linking

```markdown
[[Note Name]]                    — basic wikilink
[[Note Name|Display Text]]       — custom display text
[[Note Name#Heading]]            — link to heading
[[Note Name#^block-id]]          — link to block
![[Note Name]]                   — embed full note
![[Note Name#Section]]           — embed section
![[image.png|300]]               — embed image with width
![[document.pdf#page=2]]         — embed PDF page
```

- Use `[[wikilinks]]` for all internal vault links
- Use standard `[text](url)` for external URLs only
- Obsidian automatically tracks renames

## Frontmatter Properties

```yaml
---
title: Note Title
date: 2026-03-13
tags: [tag1, tag2]
aliases: [alternate name]
cssclasses: [class-name]
---
```

## Callouts

```markdown
> [!note] Optional Title
> Content here

> [!tip] Tip
> Content

> [!warning]
> Content

> [!info]+ Expanded by default
> Content

> [!question]- Collapsed by default
> Content
```

Supported types: `note`, `tip`, `info`, `warning`, `danger`, `error`, `success`, `question`, `quote`, `abstract`, `todo`, `example`, `bug`, `important`, `caution`, `failure`

## Tags

```markdown
#tag
#nested/tag
#multi-word-tag
```

## Additional Syntax

```markdown
==highlighted text==             — highlight
%%comment%%                      — hidden comment
$E = mc^2$                       — inline LaTeX
$$\sum_{i=1}^{n} i$$             — block LaTeX
^block-id                        — block reference anchor
[^1]: Footnote text              — footnote
```

## Mermaid Diagrams

````markdown
```mermaid
graph TD
  A --> B
  B --> C
```
````
