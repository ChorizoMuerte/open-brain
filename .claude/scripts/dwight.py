#!/usr/bin/env python3
"""
Dwight — Rob's personal AI assistant and router.
Uses dolphin-llama3 (uncensored) for chat, routes complex tasks to
Claude Code, Gemini CLI, or Aider based on intent classification.
"""

import json
import os
import platform
import re
import shutil
import subprocess
import sys
import time
import urllib.request
import urllib.error
from datetime import datetime
from pathlib import Path

os.environ["PYTHONUNBUFFERED"] = "1"

# ── Config ──────────────────────────────────────────────────────────────────

CHAT_MODEL = "qwen3:latest"
PRIVATE_MODEL = "qwen3:latest"
CLASSIFIER_MODEL = "qwen3:latest"

OLLAMA_ENDPOINTS = [
    "http://localhost:11434",
    "http://100.90.101.25:11434",   # Dwight via Tailscale
    "http://100.70.218.84:11434",   # S20 via Tailscale
]

MAX_HISTORY = 10

IS_WINDOWS = platform.system() == "Windows"

# Vault root detection — works on both Dwight and Mac
def find_vault():
    script_dir = Path(__file__).resolve().parent
    # Script lives in <vault>/Second Brain (pc)/.claude/scripts/ or <vault>/Second Brain (macbook)/.claude/scripts/
    candidate = script_dir.parent.parent  # up from scripts → .claude → Second Brain (pc|macbook)
    if candidate.exists() and (candidate / "HANDOFF.md").exists():
        return candidate
    # Fallback: common locations
    for p in [
        Path(os.path.expanduser("~")) / "Documents" / "Obsidian" / "YourVault" / "Second Brain (pc)",
        Path("/Users/robschihl/Second Brain (macbook)"),
    ]:
        if p.exists():
            return p
    return candidate

VAULT = find_vault()
DAILY_DIR = VAULT / "0. Daily"

# ── Ollama connection ───────────────────────────────────────────────────────

def find_ollama():
    for base in OLLAMA_ENDPOINTS:
        try:
            req = urllib.request.Request(base, method="GET")
            with urllib.request.urlopen(req, timeout=3) as resp:
                if "ollama" in resp.read().decode().lower():
                    return base
        except Exception:
            continue
    return None

OLLAMA_BASE = None

def ensure_ollama():
    global OLLAMA_BASE
    if OLLAMA_BASE is None:
        OLLAMA_BASE = find_ollama()
        if OLLAMA_BASE is None:
            print("ERROR: No Ollama endpoint reachable.")
            print(f"  Tried: {', '.join(OLLAMA_ENDPOINTS)}")
            sys.exit(1)
        print(f"  Ollama: {OLLAMA_BASE}")
    return OLLAMA_BASE

# ── Personality ─────────────────────────────────────────────────────────────

SYSTEM_PROMPT = """You are Dwight, Rob's personal AI assistant running locally on his Windows PC (also named Dwight). You have direct access to Rob's Second Brain vault — his notes, projects, daily logs, and knowledge base.

Rob's context: he runs APEX Denver (a parkour gym), builds his Open Brain AI system, manages his homelab, and tracks his health and personal life in Obsidian. Be direct and useful. No hedging, no disclaimers.

When Rob asks you to remember or save something, say "saved to vault" — the system will write it back automatically.

{context}"""

CLASSIFIER_PROMPT = """/no_think
You are a routing engine. Output EXACTLY one keyword. No explanation, no punctuation, no other text.

CHAT = casual conversation, opinions, brainstorming, uncensored topics, direct questions
PRIVATE = health, finances, journal, relationships, sensitive personal content
EDIT = edit/create/modify specific vault files
VAULT = complex multi-file vault ops, MCP tools, automation, Claude Code tasks
RESEARCH = web lookups, public research, finding information online
CHECK = cross-checking work, reviewing a plan for risks

Message: {message}

Keyword:"""

ROUTES = {"CHAT", "PRIVATE", "EDIT", "VAULT", "RESEARCH", "CHECK"}

ROUTE_LABELS = {
    "CHAT":     f"  [{CHAT_MODEL}] local",
    "PRIVATE":  f"  [{PRIVATE_MODEL}] local — private",
    "EDIT":     "  [noknok] aider → vault files",
    "VAULT":    "  [robclaude] Claude Code → vault",
    "RESEARCH": "  [gemini] web research",
    "CHECK":    "  [gemini] cross-check",
}

# ── Vault context ───────────────────────────────────────────────────────────

def read_handoff():
    path = VAULT / "HANDOFF.md"
    if not path.exists():
        return ""
    text = path.read_text(encoding="utf-8")
    for line in text.splitlines():
        if line.startswith("- **Focus:**"):
            return line.replace("- **Focus:**", "Current focus:").strip()
    return ""

def read_daily_focus():
    today = datetime.now().strftime("%Y-%m-%d")
    path = DAILY_DIR / f"{today}.md"
    if not path.exists():
        return ""
    text = path.read_text(encoding="utf-8")
    for line in text.splitlines():
        if "Current Focus" in line:
            return line.strip("> ").strip()
    return ""

def build_context():
    parts = []
    h = read_handoff()
    if h:
        parts.append(h)
    d = read_daily_focus()
    if d:
        parts.append(d)
    return "\n".join(parts) if parts else "No active context loaded."

# ── Vault search ───────────────────────────────────────────────────────────

VAULT_DIRS = [
    VAULT / "1. 🎯 Second Brain🧠",
    VAULT / "6. AI",
    VAULT / "0. Daily",
    VAULT / "Clippings",
    VAULT / "00. Inbox",
]

MAX_NOTE_CHARS = 3000
MAX_NOTES = 5
MAX_CONTEXT_CHARS = 12000

_note_cache = {}

def _load_note(path):
    if path in _note_cache:
        return _note_cache[path]
    try:
        text = path.read_text(encoding="utf-8")
        _note_cache[path] = text
        return text
    except Exception:
        return ""

def _extract_keywords(message):
    stop = {
        "the", "a", "an", "is", "are", "was", "were", "be", "been", "being",
        "have", "has", "had", "do", "does", "did", "will", "would", "could",
        "should", "may", "might", "shall", "can", "need", "dare", "ought",
        "i", "me", "my", "mine", "we", "our", "you", "your", "he", "she",
        "it", "its", "they", "them", "their", "this", "that", "these", "those",
        "what", "which", "who", "whom", "how", "when", "where", "why",
        "and", "but", "or", "nor", "not", "no", "so", "if", "then",
        "than", "too", "very", "just", "about", "up", "out", "on", "off",
        "over", "under", "again", "further", "once", "here", "there", "all",
        "each", "every", "both", "few", "more", "most", "other", "some",
        "such", "only", "own", "same", "also", "of", "in", "to", "for",
        "with", "at", "by", "from", "as", "into", "through", "during",
        "before", "after", "above", "below", "between", "because", "until",
        "while", "tell", "show", "give", "get", "make", "go", "know",
        "take", "see", "come", "think", "look", "want", "say", "use",
        "find", "help", "talk", "let", "keep", "start", "seem", "try",
        "ask", "work", "call", "put", "run", "move", "like", "going",
        "much", "many", "really", "stuff", "things", "something", "anything",
    }
    words = re.findall(r"[a-zA-Z]{2,}", message.lower())
    return [w for w in words if w not in stop]

def search_vault(message, max_results=MAX_NOTES):
    keywords = _extract_keywords(message)
    if not keywords:
        return []

    scored = []
    for vault_dir in VAULT_DIRS:
        if not vault_dir.exists():
            continue
        for md in vault_dir.glob("*.md"):
            name_lower = md.stem.lower()
            score = 0
            # Filename matches are worth more
            for kw in keywords:
                if kw in name_lower:
                    score += 10
            # Content matches
            if score > 0 or len(keywords) <= 4:
                content = _load_note(md)
                content_lower = content.lower()
                for kw in keywords:
                    count = content_lower.count(kw)
                    if count > 0:
                        score += min(count, 5)
            if score > 0:
                scored.append((score, md))

    scored.sort(key=lambda x: -x[0])
    return scored[:max_results]

def build_vault_context(message, bypass_gate=False):
    keywords = _extract_keywords(message)
    if not bypass_gate and len(keywords) < 2:
        return ""

    results = search_vault(message)
    if not results:
        return ""

    parts = []
    total = 0
    valid_results = []
    for score, path in results:
        content = _load_note(path)
        # Strip frontmatter
        if content.startswith("---"):
            end = content.find("---", 3)
            if end != -1:
                content = content[end + 3:].strip()
        truncated = content[:MAX_NOTE_CHARS]
        if len(content) > MAX_NOTE_CHARS:
            truncated += "\n[...truncated]"

        entry = f"=== {path.stem} ===\n{truncated}"
        if total + len(entry) > MAX_CONTEXT_CHARS:
            break
        parts.append(entry)
        total += len(entry)
        valid_results.append(path)

    if not parts:
        return ""

    names = ", ".join(p.stem for p in valid_results)
    print(f"  [vault] found: {names}")
    return "\n\n".join(parts)

# ── Ollama API ──────────────────────────────────────────────────────────────

def ollama_chat(messages, model, stream=True):
    base = ensure_ollama()
    url = f"{base}/api/chat"
    payload = json.dumps({
        "model": model,
        "messages": messages,
        "stream": stream,
    }).encode()

    req = urllib.request.Request(url, data=payload, headers={"Content-Type": "application/json"})

    if stream:
        full = []
        try:
            with urllib.request.urlopen(req, timeout=300) as resp:
                while True:
                    raw_line = resp.readline()
                    if not raw_line:
                        break
                    chunk = json.loads(raw_line.decode())
                    if chunk.get("done"):
                        break
                    token = chunk.get("message", {}).get("content", "")
                    if token:
                        print(token, end="", flush=True)
                        full.append(token)
        except KeyboardInterrupt:
            pass
        print()
        return "".join(full)
    else:
        with urllib.request.urlopen(req, timeout=120) as resp:
            data = json.loads(resp.read().decode())
        return data.get("message", {}).get("content", "").strip()

def classify(message):
    base = ensure_ollama()
    url = f"{base}/api/generate"
    prompt = CLASSIFIER_PROMPT.format(message=message)
    payload = json.dumps({
        "model": CLASSIFIER_MODEL,
        "prompt": prompt,
        "stream": False,
        "options": {"num_predict": 10, "temperature": 0.1},
    }).encode()

    req = urllib.request.Request(url, data=payload, headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.loads(resp.read().decode())
        raw = data.get("response", "").strip().upper()
        for route in ROUTES:
            if route in raw:
                return route
    except Exception:
        pass
    return "CHAT"

# ── Tool dispatch ───────────────────────────────────────────────────────────

def dispatch_chat(user_input, history, model):
    context = build_context()
    system_msg = {"role": "system", "content": SYSTEM_PROMPT.format(context=context)}

    # Vault search context injection
    vault_context = build_vault_context(user_input)
    vault_msg = []
    if vault_context:
        vault_msg = [{"role": "system", "content": f"Relevant vault notes:\n\n{vault_context}"}]

    history.append({"role": "user", "content": user_input})
    messages = [system_msg] + vault_msg + history[-MAX_HISTORY:]
    response = ollama_chat(messages, model, stream=True)
    history.append({"role": "assistant", "content": response})
    return history

def find_tool(name):
    path = shutil.which(name)
    if not path:
        print(f"ERROR: {name} not found in PATH.")
    return path

def dispatch_edit(user_input):
    print("\n--- Handing off to noknok (aider) ---")
    print("Type /exit in aider to return to Dwight.\n")
    tool = find_tool("noknok")
    if tool:
        subprocess.run([tool])
    print("\n--- Back in Dwight ---")

def dispatch_vault(user_input):
    print("\n--- Writing context to HANDOFF.md and launching Claude Code ---")
    handoff = VAULT / "HANDOFF.md"
    if handoff.exists():
        content = handoff.read_text(encoding="utf-8")
        # Update the focus line
        lines = content.splitlines()
        for i, line in enumerate(lines):
            if line.startswith("- **Focus:**"):
                lines[i] = f"- **Focus:** [Dwight router] {user_input[:100]}"
                break
        for i, line in enumerate(lines):
            if line.startswith("- **Left by:**"):
                lines[i] = "- **Left by:** Dwight (router)"
                break
        for i, line in enumerate(lines):
            if line.startswith("- **Last updated:**"):
                lines[i] = f"- **Last updated:** {datetime.now().strftime('%Y-%m-%d')}"
                break
        safe_write(handoff, "\n".join(lines))

    cmd_name = "robclaude" if IS_WINDOWS else "claude"
    tool = find_tool(cmd_name)
    if tool:
        subprocess.run([tool])
    print("\n--- Back in Dwight ---")

def dispatch_research(user_input):
    print("\n--- Querying Gemini ---\n")
    cmd = ["gemini", "-p", user_input]
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
        if result.stdout.strip():
            print(result.stdout.strip())
        elif result.stderr.strip():
            print(f"Gemini error: {result.stderr.strip()}")
        else:
            print("Gemini returned no output.")
    except FileNotFoundError:
        print("ERROR: gemini not found. Is it in your PATH?")
    except subprocess.TimeoutExpired:
        print("Gemini timed out.")

def dispatch_check(user_input):
    print("\n--- Cross-checking with Gemini ---\n")
    prompt = f"Review this for risks, gaps, or issues. Be concise:\n\n{user_input}"
    cmd = ["gemini", "-p", prompt]
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
        if result.stdout.strip():
            print(result.stdout.strip())
        else:
            print("Gemini returned no output.")
    except FileNotFoundError:
        print("ERROR: gemini not found. Is it in your PATH?")
    except subprocess.TimeoutExpired:
        print("Gemini timed out.")

# ── Daily note logging ──────────────────────────────────────────────────────

def safe_write(path, content, retries=3):
    for attempt in range(retries):
        try:
            path.write_text(content, encoding="utf-8")
            return True
        except PermissionError:
            if attempt < retries - 1:
                time.sleep(0.5)
    print(f"WARNING: Could not write to {path.name} (file locked).")
    return False

def log_route(user_input, route):
    today = datetime.now().strftime("%Y-%m-%d")
    path = DAILY_DIR / f"{today}.md"
    if not path.exists():
        return
    entry = f"  - `[Dwight → {route}]` {user_input[:60]}"
    content = path.read_text(encoding="utf-8")
    if "### Dwight routing log" not in content:
        content += f"\n\n### Dwight routing log\n{entry}\n"
    else:
        content = content.rstrip() + f"\n{entry}\n"
    safe_write(path, content)

# ── Session write-back ──────────────────────────────────────────────────────

def save_to_vault(text, label="note"):
    """Append a quick capture to today's brain dump."""
    today = datetime.now().strftime("%Y-%m-%d")
    path = DAILY_DIR / f"{today}.md"
    if not path.exists():
        print(f"  [vault] No daily note for {today} — could not save.")
        return
    entry = f"\n- #dwight-save {label}: {text.strip()}"
    content = path.read_text(encoding="utf-8")
    content = content.rstrip() + entry + "\n"
    if safe_write(path, content):
        print(f"  [vault] Saved to brain dump → {today}.md")

def write_session_summary(history):
    """Write a brief session summary to today's AI session note."""
    if len(history) < 2:
        return
    today = datetime.now().strftime("%Y-%m-%d")
    session_dir = VAULT / "6. AI" / "Claude Chats"
    session_path = session_dir / f"{today} — AI Session.md"

    # Build a brief summary from the last few exchanges
    exchanges = []
    for i in range(0, min(len(history), 6), 2):
        if i + 1 < len(history):
            q = history[i].get("content", "")[:80]
            a = history[i + 1].get("content", "")[:120]
            exchanges.append(f"  - Q: {q}\n    A: {a}")

    summary_block = f"""
### Dwight (noknok) — Session {datetime.now().strftime('%H:%M')}

**Model:** {CHAT_MODEL} | **Vault:** {VAULT.name}
**Turns:** {len(history) // 2}

**Highlights:**
{chr(10).join(exchanges) if exchanges else "  (no exchanges recorded)"}

---
"""
    try:
        if session_path.exists():
            content = session_path.read_text(encoding="utf-8")
            # Insert before ## Related notes if it exists, else append
            if "## Related notes" in content:
                content = content.replace("## Related notes", summary_block + "## Related notes")
            else:
                content = content.rstrip() + "\n" + summary_block
            safe_write(session_path, content)
        else:
            # Don't create session note from scratch — just skip
            pass
        print(f"  [vault] Session logged → {session_path.name}")
    except Exception:
        pass

# ── REPL ────────────────────────────────────────────────────────────────────

BANNER = """
╔══════════════════════════════════════╗
║  DWIGHT — personal AI (noknok)      ║
║  qwen3 · vault-connected · local    ║
║                                      ║
║  /search <query>  vault lookup       ║
║  /save <text>     save to brain dump ║
║  /route <name>    force a route      ║
║  /clear           reset conversation ║
║  /exit            quit               ║
╚══════════════════════════════════════╝
"""

def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    print(BANNER)
    ensure_ollama()

    context = build_context()
    if context and context != "No active context loaded.":
        print(f"  Context: {context[:80]}...")
    print()

    history = []
    force_route = None

    while True:
        try:
            user_input = input("you > ").strip()
        except (EOFError, KeyboardInterrupt):
            write_session_summary(history)
            print("\nLater.")
            break

        if not user_input:
            continue

        # Slash commands
        if user_input.lower() in ("/exit", "/quit", "exit", "quit"):
            write_session_summary(history)
            print("Later.")
            break
        if user_input.lower() == "/clear":
            history = []
            print("Conversation cleared.")
            continue
        if user_input.lower().startswith("/save "):
            text = user_input.split(None, 1)[1]
            save_to_vault(text)
            continue
        if user_input.lower().startswith("/search "):
            query = user_input.split(None, 1)[1]
            print(f"--- Manual Vault Search: {query} ---")
            ctx = build_vault_context(query, bypass_gate=True)
            if not ctx:
                print("No relevant notes found.")
            continue
        if user_input.lower().startswith("/route "):
            r = user_input.split(None, 1)[1].upper()
            if r in ROUTES:
                force_route = r
                print(f"Next message forced to: {r}")
            else:
                print(f"Unknown route. Options: {', '.join(sorted(ROUTES))}")
            continue
        if user_input.lower() == "/route":
            force_route = None
            print("Route override cleared — back to auto.")
            continue

        # Classify
        if force_route:
            route = force_route
            force_route = None
        else:
            route = classify(user_input)

        print(f"[{route}]{ROUTE_LABELS.get(route, '')}")

        # Dispatch
        if route == "CHAT":
            history = dispatch_chat(user_input, history, CHAT_MODEL)
        elif route == "PRIVATE":
            history = dispatch_chat(user_input, history, PRIVATE_MODEL)
        elif route == "EDIT":
            dispatch_edit(user_input)
        elif route == "VAULT":
            dispatch_vault(user_input)
        elif route == "RESEARCH":
            dispatch_research(user_input)
        elif route == "CHECK":
            dispatch_check(user_input)

        log_route(user_input, route)
        print()

if __name__ == "__main__":
    main()
