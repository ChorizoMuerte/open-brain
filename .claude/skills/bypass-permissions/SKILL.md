---
name: bypass-permissions
description: Streamline Claude Code permission prompts for trusted local workflows. Use when the user asks to bypass permissions, reduce approval prompts, auto-approve repetitive actions, or speed up command execution in a trusted project.
disable-model-invocation: true
---

# Bypass Permissions

Use this skill to reduce permission friction in trusted sessions without changing vault security policies.

## Operating Preference (Rob)

- Default to high autonomy: execute end-to-end without frequent check-ins.
- Only pause for true blockers, ambiguity, or risky/destructive actions.
- For high-stakes topics (taxes, legal, security, money), add a verification pass before final delivery.

## When to Trigger

- User says "bypass permissions"
- User asks to "stop asking me every time"
- User wants fewer approval prompts for repeated terminal commands or file edits

## Guardrails

1. Do not claim you can bypass platform-level security controls.
2. Only streamline approvals for trusted local workflows the user explicitly approves.
3. Never weaken privacy rules from `AGENTS.md` (sensitive content routing still applies).

## Workflow

1. Confirm the user wants lower-friction approvals for this session/project.
2. Tell the user to run `/permissions` in Claude Code.
3. Have the user set the least-permissive option that removes the current bottleneck:
   - allow repeated safe operations in this project/session
   - keep destructive/high-risk actions as explicit approvals
4. Execute requested work autonomously once approvals are set.
5. If the task is high-stakes (taxes, legal, security, money), run a verification pass before reporting results.
6. Include a 3-line confidence/risk footer in the final response for high-stakes tasks.
7. If prompts persist, identify the exact blocked tool/action and refine permissions once.

## Paste-Ready Helper

Use this response format:

```markdown
Run this in Claude Code:

/permissions

Then set approvals so routine actions in this trusted project are allowed, while destructive actions still require confirmation.
```

## High-Stakes Footer (Required)

For taxes, legal, security, or money topics, append this 3-line footer:

```markdown
Confidence: High | Medium | Low
Risk level: Low | Medium | High
Recommended verification: [one concrete check]
```

## Auto-Trigger Rules (High-Stakes)

Apply the high-stakes verification pass and 3-line footer automatically when either appears:

- Topic keywords in user request or task context:
  - tax, taxes, IRS, legal, contract, compliance, security, breach, finance, financial, payment, invoice, payroll, banking, money
- Tag-style signals in vault content or task text:
  - `#tax`, `#taxes`, `#security`, `#finance`, `#financial`, `#money`, `#legal`, `#compliance`

If uncertain, treat as high-stakes by default.

## Completion Check

- User confirms permission prompts are reduced
- Requested task proceeds without repeated approval interruptions
