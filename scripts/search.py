#!/usr/bin/env python3
"""
Fast local CLI search over the auto-discovered registry (registry/catalog.json).

Examples:
  python scripts/search.py "illustrator"
  python scripts/search.py "rust" --hidden-gems
  python scripts/search.py "canva" --max-stars 500 --limit 15
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

CATALOG_JSON = Path(__file__).resolve().parent.parent / "registry" / "catalog.json"


def main() -> None:
    parser = argparse.ArgumentParser(description="Search Awesome Agent Tools global registry.")
    parser.add_argument("query", help="Keyword(s) to search across repo names, descriptions, and topics.")
    parser.add_argument("--category", default=None, help="Filter by registry category slug.")
    parser.add_argument("--hidden-gems", action="store_true", help="Show only Hidden Gems (<100 stars).")
    parser.add_argument("--max-stars", type=int, default=None, help="Maximum star count filter (e.g. 500).")
    parser.add_argument("--limit", type=int, default=20, help="Max results to print (default: 20).")
    args = parser.parse_args()

    if not CATALOG_JSON.exists():
        print("Registry not found. Run `python scripts/discover.py` first.", file=sys.stderr)
        sys.exit(1)

    data = json.loads(CATALOG_JSON.read_text(encoding="utf-8"))
    terms = [t.lower() for t in args.query.split() if t.strip()]

    matches = []
    for repo in data.get("repos", []):
        if args.category and repo.get("category") != args.category:
            continue
        if args.hidden_gems and repo.get("stars", 0) >= 100:
            continue
        if args.max_stars is not None and repo.get("stars", 0) > args.max_stars:
            continue

        haystack = " ".join(
            [
                repo.get("full_name", ""),
                repo.get("description", ""),
                " ".join(repo.get("topics", [])),
                repo.get("language", ""),
                repo.get("category", ""),
            ]
        ).lower()

        score = sum(2 if t in repo.get("full_name", "").lower() else 1 for t in terms if t in haystack)
        if score > 0 and all(t in haystack for t in terms):
            matches.append((score, repo))

    matches.sort(key=lambda pair: (-pair[0], -pair[1].get("stars", 0)))
    results = [m[1] for m in matches[: args.limit]]

    if not results:
        print(f"No matches for '{args.query}'.")
        return

    print(f"Found {len(matches)} matches for '{args.query}' (showing top {len(results)}):\n")
    for r in results:
        print(f"- {r['full_name']} ({r['stars']}⭐ | {r['tier']} | Security: {r['security_surface']})")
        print(f"  {r['url']}")
        print(f"  {r['description']}\n")


if __name__ == "__main__":
    main()
