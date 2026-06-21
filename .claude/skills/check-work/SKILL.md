---
name: check-work
description: Cross-check Claude's answer against Gemini CLI. Use when the user says "check your work", "verify this", "compare with Gemini", or asks for a second opinion. Sends the same question to Gemini and shows where the two answers agree or differ.
---

# Check Work Skill

Runs the same question through Gemini CLI and compares its answer to Claude's. Use this to catch errors, validate reasoning, or surface alternative perspectives.

## When to Trigger

- User says "check your work"
- User says "verify that" / "double-check" / "compare with Gemini"
- User explicitly asks for a second opinion on a Claude answer

## Workflow

1. **Identify the question** — extract the core question or task from the conversation (not the full chat, just the essential prompt)
2. **Run Gemini** — use **`OgeminiPro`** first; if quota/limit error, retry with **`Ogemini`**:

```powershell
OgeminiPro -p "PROMPT HERE" -o text 2>&1
# fallback:
Ogemini -p "PROMPT HERE" -o text 2>&1
```

For longer prompts, write to a temp file and pipe in:

```powershell
@'
Your question here
'@ | Set-Content -Encoding utf8 $env:TEMP\gemini_check.txt
OgeminiPro -p (Get-Content $env:TEMP\gemini_check.txt -Raw) -o text 2>&1
```

3. **Compare** — show both answers side by side and call out agreements and discrepancies
4. **Give a verdict** — state whether the answers align, which is more complete, or flag anything that needs follow-up

## Calling Gemini (HUE PowerShell)

See **`AI.md`** § HUE aliases. Prefer **`OgeminiPro`** then **`Ogemini`** fallback. If both hit limit, report auth issue (`GEMINI.md` § Auth & quota troubleshooting) — do not assume paid plan is exhausted.

## Output Format

Present results like this:

---

### Claude's Answer
[Summary of what Claude said]

### Gemini's Answer
[Gemini's response, lightly formatted]

### Comparison
- **Agree on:** ...
- **Differ on:** ...
- **Verdict:** [Which answer is more accurate/complete, or "both align — answer is solid"]

---

## Notes

- Keep the prompt sent to Gemini focused — don't dump the entire conversation, just the core question and necessary context
- If Gemini returns an error or times out, note it and fall back to Claude's answer
- Gemini has web access by default; if the question is factual, its answer may be more current
- Don't send private vault content to Gemini (per privacy rules in CLAUDE.md)
