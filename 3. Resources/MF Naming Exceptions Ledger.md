---
cssclasses: [hide-properties]
tags: [reference, naming, governance, ai]
updated: 2026-04-22
para_bucket: resources
status: active
updated: 2026-05-04
---

# MF Naming Exceptions Ledger

> [!abstract] 📍 [[🏠 Home]] · [[🏠 Home#Resources|Resources]] · [[AI Architecture HUB]]

This ledger records where `MD` is still allowed after the MF migration.

## Rule

Default to **MF** wording everywhere for master-file language.

`MD` is allowed only in:

- medical context
- legacy compatibility bridges
- quoted historical archives
- technical markdown format references
- external IDs/acronyms not related to naming convention

## Allowed Exceptions

### Medical Context

- `Dr adam dementia neurologist.md` — doctor credential (`Dr. ... MD`) and clinical shorthand (`MD/NP`)

### Legacy Compatibility

- `md_role` metadata keys retained in governance docs during transition
- archived references to former legacy alias filenames

### Historical Archive Quotes

- `Second Brain (pc)/6. AI/Claude Chats/2026-03-20 — Email organization for schihl rob.md` contains historical quote text (`Claude.MD`) preserved as transcript evidence

### Technical Format References

- `.md` extension and markdown format references are always valid technical usage and are not governance naming terms

### External IDs / Acronyms

- Keep `MD` when it is part of an external identifier or acronym unrelated to MF naming convention

## Legacy Alias Retirement Status

- `MD-*` redirect notes retired on 2026-04-22
- MF aliases are now the active browse layer
