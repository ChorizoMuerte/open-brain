---
name: tasks
description: Task triage and management. Use when the user says "triage my tasks", "gather my tasks", "organize my todos", or asks to create/review tasks. Applies the APEX/Personal split with PARA-style project vs. area distinction and Eisenhower prioritization.
---

# Tasks Skill

## Two Lists

All tasks belong to one of two lists:
- **APEX** — work tasks (Rob's business)
- **Personal** — everything else (health, relationships, home, hobbies, growth)

## Task Structure (PARA-Inspired)

Within each list, tasks are either:
- **Project tasks** — tied to a specific goal with a deadline (e.g., "Launch workshop by April 15")
- **Area tasks** — ongoing maintenance with no end date (e.g., "Weekly meal prep", "Review financials")

## Priority (Eisenhower Matrix)

When triaging, tag each task:
- `🔴 Do` — urgent + important (do today)
- `🟡 Schedule` — important, not urgent (block time for it)
- `🔵 Delegate` — urgent, not important (hand off or automate)
- `⚪ Drop` — neither urgent nor important (delete or archive)

## Task Format in Vault

Tasks live as checkboxes in daily notes or in `[[Task Management Hub]]`:

```markdown
- [ ] 🔴 APEX | Finalize workshop pricing — due 03-20
- [ ] 🟡 Personal | Schedule dentist appointment
- [ ] 🔵 APEX | Order new mats — delegate to staff
```

Format: `- [ ] {priority} {list} | {task description} — {due date if project}`

## Triage Workflow

When Rob says "triage my tasks", "gather my tasks", or "organize my todos":

1. Read today's daily note `### Notes:` and **`### Brain dump`** sections
2. Extract anything that looks like an action item (leave originals in the brain dump unless Rob explicitly asks to move or rewrite them)
3. For each item, determine:
   - **List:** APEX or Personal?
   - **Type:** Project (has an end goal) or Area (ongoing)?
   - **Priority:** 🔴 🟡 🔵 or ⚪?
4. Present the triaged list to Rob for confirmation before writing anything
5. After approval, add tasks to the daily note's `### Notes:` section in the format above

## Rules

- Never push tasks to Apple Reminders or Google Tasks directly — present them to Rob first
- Default to `🟡 Schedule` if priority is unclear
- If a task references an existing note, link it with `[[wikilinks]]`
- Keep the daily note clean — max 10 active tasks visible
- Completed tasks stay in the note with `- [x]` so there's a record
