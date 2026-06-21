"""
vault_semantic_search.py — local semantic search for Second Brain V2 notes.

Uses: ChromaDB (local persistence) + nomic-embed-text via Ollama (no API calls)

Usage:
  python vault_semantic_search.py ingest          # index all vault notes
  python vault_semantic_search.py search "query"  # semantic search
  python vault_semantic_search.py search "query" --n 10  # top 10 results
  python vault_semantic_search.py stats           # show collection stats

Storage: C:\\Users\\<YOUR_WINDOWS_USER>\\AppData\\Local\\open-brain\\chroma
Privacy: 100% local — embeddings stay on HUE, no cloud API calls
"""

import argparse
import glob
import hashlib
import io
import json
import os
import platform
import sys

import requests

# Force UTF-8 I/O on Windows (avoids charmap errors with emoji/Unicode vault paths)
if hasattr(sys.stdout, "buffer"):
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "buffer"):
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")

if platform.system() == "Darwin":
    VAULT_PATH = os.path.expanduser(
        "~/Library/CloudStorage/GoogleDrive-rob@apexdenver.com/My Drive/Personal/2. P:Areas/Second Brain V2"
    )
    CHROMA_PATH = os.path.expanduser("~/Library/Application Support/open-brain/chroma")
else:
    VAULT_PATH = r"H:\My Drive\Personal\2. P Areas\Second Brain V2"
    CHROMA_PATH = r"C:\Users\<YOUR_WINDOWS_USER>\AppData\Local\open-brain\chroma"

OLLAMA_URL = "http://localhost:11434/api/embeddings"
EMBED_MODEL = "nomic-embed-text"

# Folders to skip during ingest (not useful for semantic search)
SKIP_PREFIXES = (
    "0. Daily",
    ".claude",
    ".obsidian",
    "5. Settings/Distribution",
    "5. Settings\\Distribution",
    "00. Inbox/_archive",
    "00. Inbox\\_archive",
)

MAX_CHARS = 4096  # nomic-embed-text context window


def get_embedding(text: str) -> list[float]:
    # Pre-encode as UTF-8 bytes to avoid Windows charmap issues in requests internals
    payload = json.dumps(
        {"model": EMBED_MODEL, "prompt": text[:MAX_CHARS]},
        ensure_ascii=False
    ).encode("utf-8")
    resp = requests.post(
        OLLAMA_URL,
        data=payload,
        headers={"Content-Type": "application/json; charset=utf-8"},
        timeout=30,
    )
    resp.raise_for_status()
    return resp.json()["embedding"]


def should_skip(rel_path: str) -> bool:
    return any(rel_path.startswith(p) for p in SKIP_PREFIXES)


def ingest(vault_path: str = VAULT_PATH, force: bool = False) -> None:
    import chromadb

    os.makedirs(CHROMA_PATH, exist_ok=True)
    client = chromadb.PersistentClient(path=CHROMA_PATH)
    col = client.get_or_create_collection("vault", metadata={"hnsw:space": "cosine"})

    existing_ids: set[str] = set(col.get(include=[])["ids"])

    files = glob.glob(os.path.join(vault_path, "**", "*.md"), recursive=True)
    added = skipped = errors = 0

    for f in files:
        rel = os.path.relpath(f, vault_path)
        if should_skip(rel):
            continue

        doc_id = hashlib.md5(rel.encode("utf-8")).hexdigest()
        if not force and doc_id in existing_ids:
            skipped += 1
            continue

        try:
            with open(f, encoding="utf-8", errors="ignore") as fh:
                content = fh.read()
            if len(content.strip()) < 50:
                continue

            emb = get_embedding(content)
            col.upsert(
                ids=[doc_id],
                embeddings=[emb],
                documents=[content[:500]],
                metadatas=[{"path": rel, "filename": os.path.basename(f)}],
            )
            print(f"  ✓ {rel}")
            added += 1
        except Exception as e:
            print(f"  ✗ {rel}: {e}", file=sys.stderr)
            errors += 1

    print(f"\nDone — {added} added, {skipped} skipped (already indexed), {errors} errors")
    print(f"Collection total: {col.count()} notes")
    print(f"Storage: {CHROMA_PATH}")


def search(query: str, n: int = 5) -> None:
    import chromadb

    client = chromadb.PersistentClient(path=CHROMA_PATH)
    col = client.get_or_create_collection("vault", metadata={"hnsw:space": "cosine"})

    if col.count() == 0:
        print("Collection is empty — run `ingest` first.")
        return

    emb = get_embedding(query)
    results = col.query(query_embeddings=[emb], n_results=min(n, col.count()))

    print(f"\nTop {n} results for: \"{query}\"\n" + "─" * 60)
    for i, (doc, meta, dist) in enumerate(
        zip(results["documents"][0], results["metadatas"][0], results["distances"][0])
    ):
        score = 1 - dist  # cosine distance → similarity (1=identical, 0=orthogonal)
        print(f"\n[{i+1}] {meta['path']}  (relevance: {score:.3f})")
        snippet = doc.replace("\n", " ").strip()[:200]
        print(f"    {snippet}…")


def stats() -> None:
    import chromadb

    client = chromadb.PersistentClient(path=CHROMA_PATH)
    col = client.get_or_create_collection("vault")
    print(f"Notes indexed: {col.count()}")
    print(f"Storage path:  {CHROMA_PATH}")
    print(f"Embed model:   {EMBED_MODEL} (via Ollama)")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Semantic search for Second Brain V2")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_ingest = sub.add_parser("ingest", help="Index vault notes into ChromaDB")
    p_ingest.add_argument("--vault", default=VAULT_PATH, help="Vault path override")
    p_ingest.add_argument("--force", action="store_true", help="Re-embed already-indexed notes")

    p_search = sub.add_parser("search", help="Semantic search")
    p_search.add_argument("query", nargs="+", help="Search query")
    p_search.add_argument("--n", type=int, default=5, help="Number of results (default 5)")

    sub.add_parser("stats", help="Show collection stats")

    args = parser.parse_args()

    if args.cmd == "ingest":
        ingest(args.vault, args.force)
    elif args.cmd == "search":
        search(" ".join(args.query), args.n)
    elif args.cmd == "stats":
        stats()
