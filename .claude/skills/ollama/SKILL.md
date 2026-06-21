---
name: ollama
description: Route a task to a local Ollama LLM (no API key, no network). Use for drafting, summarizing, quick Q&A, rewriting, or any task where local inference is preferred. Invoke with /ollama followed by the task.
---

# Ollama Local LLM Skill

Routes tasks to Ollama inference — **no cloud API**. Host selection is device-aware.

## Available Models

| Model | Use for |
|-------|---------|
| `qwen3:latest` (8.2B) | General tasks — drafts, summaries, Q&A, rewrites, formatting |
| `qwen3-coder:latest` | Code generation, debugging, scripting |

Default to `qwen3:latest` unless the task is code-focused.

## Routing Logic

Pick the model based on task type:
- **Writing / editing / note drafts** → `qwen3:latest`
- **Summarization / Q&A / quick lookup** → `qwen3:latest`
- **Code, scripts, regex, queries** → `qwen3-coder:latest`

## Device & host selection

| Device | Ollama host | How |
|--------|-------------|-----|
| **HUE (Windows)** | `localhost:11434` | `noknok` or `.claude/scripts/ollama_query.ps1` |
| **Mac** | HUE `100.90.101.25:11434` if reachable | `.claude/scripts/ollama_query.py` (auto-routes) |
| **Mac fallback** | S20 `100.70.218.84` via SSH :8022 | only if HUE down |

**Mac does not run Ollama locally.** Do not use `powershell` or `localhost:11434` on darwin.

Check reachability (same as `/launch` Step 0.1):

```bash
ping -c 1 -W 1 100.90.101.25 >/dev/null 2>&1 && echo HUE=up || echo HUE=down
ping -c 1 -W 1 100.70.218.84 >/dev/null 2>&1 && echo S20=up || echo S20=down
```

If both offline → tell Rob Ollama is unavailable; use Claude for sensitive work (never Gemini).

## Workflow

1. **Identify the task** — read what the user wants done
2. **Select model** — use routing table above
3. **Build the prompt** — be specific; include any relevant text/context inline
4. **Call Ollama** — use the helper below (platform-aware)
5. **Return the result** — relay Ollama's output directly, formatted as markdown

## Calling Ollama

### Cross-platform (preferred)

```bash
python3 ".claude/scripts/ollama_query.py" "qwen3:latest" "YOUR PROMPT HERE"
```

On Mac, the script auto-targets HUE (`http://100.90.101.25:11434`) when localhost is down. Override with `OLLAMA_HOST=http://host:11434`.

For multiline prompts:

```bash
cat > /tmp/ollama_prompt.txt << 'PROMPT'
Your prompt here — can be multiline
PROMPT
python3 ".claude/scripts/ollama_query.py" "qwen3:latest" "$(cat /tmp/ollama_prompt.txt)"
```

### Windows / HUE only (PowerShell)

```bash
powershell -ExecutionPolicy Bypass -NonInteractive -File ".claude/scripts/ollama_query.ps1" -Model "qwen3:latest" -Prompt "YOUR PROMPT HERE"
```

### Mac — direct HTTP (when script unavailable)

```bash
curl -s http://100.90.101.25:11434/api/chat \
  -d '{"model":"qwen3:latest","messages":[{"role":"user","content":"YOUR PROMPT"}],"stream":false}' \
  | python3 -c "import sys,json; print(json.load(sys.stdin)['message']['content'])"
```

### Mac — S20 SSH fallback (HUE offline)

```bash
ssh -p 8022 -i ~/.ssh/id_ed25519_termux_s20 TERMUX_USER@100.70.218.84 \
  "ollama run qwen3:latest 'YOUR PROMPT'"
```

Run `whoami` on S20 once to confirm `TERMUX_USER`.

## Thinking Mode (qwen3)

qwen3 has built-in chain-of-thought reasoning. For simple tasks, prepend `/no_think` to the prompt:

```bash
python3 ".claude/scripts/ollama_query.py" "qwen3:latest" "/no_think Rewrite this in plain English: ..."
```

Use `/no_think` for: simple rewrites, formatting, tag suggestions, one-sentence answers.
Leave thinking ON for: complex drafts, analysis, multi-step reasoning.

## Rules

- Always verify the target host is reachable before calling
- If Ollama is unreachable, report which nodes were tried (HUE, S20) — do not silently fall back to cloud for sensitive content
- Do not pass sensitive personal data in prompts unnecessarily
- Relay Ollama's response faithfully — do not heavily edit it unless the user asks
- Log the output file (if any was created) in today's AI session note per vault protocol
