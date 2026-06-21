#!/usr/bin/env python3
"""
ollama_query.py — Send a prompt to Ollama and print the response.

Auto-routes on Mac: tries localhost, then HUE Tailscale (100.90.101.25:11434).
Override with OLLAMA_HOST=http://host:11434

Usage:
    python ollama_query.py <model> <prompt>

Examples:
    python ollama_query.py qwen3:latest "Summarize this text: ..."
    python ollama_query.py qwen3-coder:latest "Write a Python function to..."
"""

import json
import os
import platform
import subprocess
import sys
import urllib.error
import urllib.request

HUE_OLLAMA = "http://100.90.101.25:11434"
LOCAL_OLLAMA = "http://localhost:11434"


def _ping(host: str) -> bool:
    system = platform.system().lower()
    try:
        if system == "darwin":
            result = subprocess.run(
                ["ping", "-c", "1", "-W", "1", host],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                timeout=3,
            )
        else:
            result = subprocess.run(
                ["ping", "-n", "1", "-w", "1000", host],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                timeout=3,
            )
        return result.returncode == 0
    except (subprocess.TimeoutExpired, FileNotFoundError):
        return False


def resolve_base_url() -> str:
    override = os.environ.get("OLLAMA_HOST", "").rstrip("/")
    if override:
        return override

    for base in (LOCAL_OLLAMA,):
        if _probe(base):
            return base

    if platform.system() == "Darwin" and _ping("100.90.101.25"):
        if _probe(HUE_OLLAMA):
            return HUE_OLLAMA

    return LOCAL_OLLAMA


def _probe(base_url: str) -> bool:
    try:
        req = urllib.request.Request(f"{base_url}/api/tags", method="GET")
        with urllib.request.urlopen(req, timeout=3):
            return True
    except (urllib.error.URLError, TimeoutError):
        return False


def query(model: str, prompt: str) -> str:
    base_url = resolve_base_url()
    api_url = f"{base_url}/api/chat"
    payload = json.dumps({
        "model": model,
        "messages": [{"role": "user", "content": prompt}],
        "stream": False,
    }).encode("utf-8")

    req = urllib.request.Request(
        api_url,
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            return data["message"]["content"]
    except urllib.error.URLError as e:
        return (
            f"[Ollama not reachable at {base_url}] {e.reason}\n"
            "Mac: ensure HUE is online (100.90.101.25) or set OLLAMA_HOST.\n"
            "HUE: start Ollama with `ollama serve`."
        )
    except KeyError:
        return "[Unexpected response format from Ollama]"


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: ollama_query.py <model> <prompt>")
        sys.exit(1)

    model = sys.argv[1]
    prompt = " ".join(sys.argv[2:])
    print(query(model, prompt))
