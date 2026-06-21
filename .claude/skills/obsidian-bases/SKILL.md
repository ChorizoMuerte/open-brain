---
name: obsidian-bases
description: Create and edit Obsidian Bases (.base files) with views, filters, formulas, and summaries. Use when working with .base files, creating database-like views of notes, or when the user mentions Bases, table views, card views, filters, or formulas in Obsidian.
---

# Obsidian Bases Skill

Source: https://github.com/kepano/obsidian-skills

## Workflow

1. Create a `.base` file in the vault with valid YAML content
2. Define scope with `filters` (by tag, folder, property, or date)
3. Add `formulas` (optional) for computed properties
4. Configure `views` (table, cards, list, or map)
5. Validate YAML — check quoting, formula references, required fields
6. Test in Obsidian

## Schema

```yaml
filters:
  and: []
  or: []
  not: []

formulas:
  formula_name: 'expression'

properties:
  property_name:
    displayName: "Display Name"

summaries:
  custom_name: 'values.mean().round(3)'

views:
  - type: table | cards | list | map
    name: "View Name"
    limit: 10
    groupBy:
      property: property_name
      direction: ASC | DESC
    filters:
      and: []
    order:
      - file.name
      - property_name
      - formula.formula_name
    summaries:
      property_name: Average
```

## Filter Syntax

```yaml
# Single filter
filters: 'status == "done"'

# AND
filters:
  and:
    - 'status == "done"'
    - 'priority > 3'

# OR
filters:
  or:
    - file.hasTag("book")
    - file.hasTag("article")

# NOT
filters:
  not:
    - file.hasTag("archived")
```

## File Properties Reference

| Property | Description |
|----------|-------------|
| `file.name` | File name |
| `file.basename` | Name without extension |
| `file.path` | Full path |
| `file.folder` | Parent folder |
| `file.ext` | Extension |
| `file.size` | Size in bytes |
| `file.ctime` | Created time |
| `file.mtime` | Modified time |
| `file.tags` | All tags |
| `file.links` | Internal links |
| `file.backlinks` | Backlinks |

## Formula Examples

```yaml
formulas:
  days_old: '(now() - file.ctime).days'
  days_until_due: 'if(due_date, (date(due_date) - today()).days, "")'
  status_icon: 'if(done, "✅", "⏳")'
  created: 'file.ctime.format("YYYY-MM-DD")'
```

**Key functions:** `date()`, `now()`, `today()`, `if()`, `duration()`, `file()`, `link()`

**Duration note:** `(date1 - date2)` returns Duration. Access `.days`, `.hours` etc. before calling `.round()`.

## YAML Quoting Rules

- Formulas containing `"` → wrap in single quotes: `'if(done, "Yes", "No")'`
- Simple strings → double quotes: `"My View Name"`
- Strings with `:`, `{`, `[` etc. → must be quoted

## Embedding

```markdown
![[MyBase.base]]
![[MyBase.base#View Name]]
```
