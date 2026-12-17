#!/usr/bin/env python3
"""
Global GitHub auto-discovery crawler for Awesome Agent Tools.

Scans GitHub across 14 real-world application domains for AI agent skills
(SKILL.md), MCP servers, and agent-ready CLIs — explicitly surfacing
Hidden Gems (<100 stars) and Rising repos (100-499 stars) alongside
popular repositories while filtering out forks, archived repos, and spam.

Zero external dependencies (Python 3 standard library only).
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
REGISTRY_DIR = ROOT / "registry"
CATALOG_JSON = REGISTRY_DIR / "catalog.json"
STATS_JSON = REGISTRY_DIR / "stats.json"
REGISTRY_INDEX_MD = REGISTRY_DIR / "REGISTRY_INDEX.md"

SELF_REPO = "sagara-ds/awesome-agent-tools"
API_BASE = "https://api.github.com/search/repositories"

# 14 broad real-world application domains so niche apps are never missed
CATEGORIES: dict[str, dict[str, Any]] = {
    "design-creative": {
        "title": "Design, Creative & 3D",
        "desc": "Adobe Illustrator, Photoshop, After Effects, Canva, Figma, Blender, CAD, SVG, UI/UX design skills & MCPs",
        "keywords": [
            "illustrator", "photoshop", "after effects", "premiere", "adobe", "canva",
            "figma", "blender", "cad", "freecad", "autocad", "svg", "3d", "ui/ux",
            "ui-ux", "design system", "design.md", "tailwind", "shadcn", "css", "threejs",
            "framer", "sketch", "inkscape", "gimp", "krita", "drawio", "excalidraw",
            "mermaid", "diagram", "anti-slop", "unslop", "taste-skill",
        ],
    },
    "security-and-re": {
        "title": "Security, Sandboxing & Reverse Engineering",
        "desc": "Skill scanners, sandboxes, guardrails, Ghidra, Frida, IDA, pentesting, AppSec & reverse engineering",
        "keywords": [
            "security", "reverse engineer", "ghidra", "frida", "ida", "radare", "rizin",
            "binary", "decompile", "malware", "pentest", "vulnerability", "guardrail",
            "sandbox", "landlock", "seccomp", "skillspector", "garak", "audit", "ctf",
            "yara", "apk", "exploit", "owasp", "red team", "burp", "nmap", "wireshark",
        ],
    },
    "computer-use-and-desktop": {
        "title": "Computer Use, OS & Desktop Control",
        "desc": "GUI automation, macOS/Windows/Linux desktop control, Android/iOS, AppleScript, OBS & local apps",
        "keywords": [
            "computer use", "computer-use", "desktop automation", "gui automation",
            "macos", "applescript", "windows automation", "screen control", "accessibility",
            "scrcpy", "adb", "android control", "ios simulator", "mobile automation",
            "obs", "libreoffice", "cli-anything", "mouse", "keyboard", "screenshot",
            "virtual desktop", "vnc", "xdotool", "pyautogui",
        ],
    },
    "browser-web-and-scraping": {
        "title": "Browser, Web Automation & Scraping",
        "desc": "Playwright, Puppeteer, Chrome CDP, autonomous web agents, web scraping & search MCPs",
        "keywords": [
            "browser", "playwright", "puppeteer", "selenium", "chrome", "cdp", "devtools",
            "scrap", "crawl", "spider", "firecrawl", "opencli", "browser-use", "web search",
            "tavily", "exa", "searxng", "fetch", "html", "dom", "website",
        ],
    },
    "systems-rust-and-infra": {
        "title": "Systems, Rust, Cloud & DevOps",
        "desc": "Rust, Go, C/C++, Docker, Kubernetes, Terraform, AWS, GCP, Cloudflare, Linux & infrastructure",
        "keywords": [
            "rust", "cargo", "golang", "c++", "cmake", "zig", "kubernetes", "k8s",
            "docker", "terraform", "ansible", "aws", "gcp", "azure", "cloudflare",
            "vercel", "netlify", "devops", "linux", "ssh", "systemd", "prometheus",
            "grafana", "sentry", "datadog", "helm", "nginx", "infra",
        ],
    },
    "productivity-office-and-notes": {
        "title": "Productivity, Office, Notes & Chat Apps",
        "desc": "Obsidian, Notion, Google Workspace, Excel, Slack, Discord, Telegram, WhatsApp, Jira & Linear",
        "keywords": [
            "obsidian", "notion", "google docs", "google sheets", "google drive", "gmail",
            "google calendar", "gworkspace", "excel", "word", "powerpoint", "pdf", "docx",
            "slack", "discord", "telegram", "whatsapp", "teams", "email", "imap", "smtp",
            "jira", "linear", "trello", "asana", "airtable", "todoist", "apple notes",
            "calendar", "markdown notes", "second brain", "feishu", "lark", "dingtalk",
        ],
    },
    "data-databases-and-analytics": {
        "title": "Databases, SQL & Data Analytics",
        "desc": "PostgreSQL, SQLite, MySQL, MongoDB, Redis, DuckDB, Snowflake, BigQuery, Supabase & BI tools",
        "keywords": [
            "postgres", "postgresql", "sqlite", "mysql", "mariadb", "mongodb", "redis",
            "duckdb", "clickhouse", "snowflake", "bigquery", "supabase", "firebase",
            "prisma", "sql", "database", "analytics", "pandas", "jupyter", "dbt",
            "elasticsearch", "neo4j", "graphql", "kafka",
        ],
    },
    "memory-rag-and-knowledge": {
        "title": "Agent Memory, RAG & Knowledge Graphs",
        "desc": "Long-term agent memory, knowledge graphs, vector stores, semantic search & context engines",
        "keywords": [
            "memory", "mem0", "hindsight", "knowledge graph", "rag", "vector", "milvus",
            "qdrant", "chroma", "pinecone", "weaviate", "embedding", "semantic search",
            "context window", "context7", "context-mode", "fts5", "bm25", "zep",
        ],
    },
    "media-audio-and-video": {
        "title": "Media, Video, Audio & Image Gen",
        "desc": "FFmpeg, yt-dlp, video clipping, Whisper STT, TTS, music/DAW, ComfyUI & image generation",
        "keywords": [
            "video", "audio", "ffmpeg", "yt-dlp", "youtube", "bilibili", "whisper",
            "speech", "tts", "voice", "music", "ableton", "spotify", "podcast",
            "comfyui", "stable diffusion", "image generation", "flux", "clip", "subtitle",
            "transcript", "remotion", "manim", "audacity", "davinci",
        ],
    },
    "finance-business-and-commerce": {
        "title": "Finance, Business, Crypto & E-Commerce",
        "desc": "Stripe, Shopify, trading, crypto/Web3, accounting, CRM, Salesforce, HubSpot & SEO",
        "keywords": [
            "stripe", "shopify", "finance", "trading", "stock", "yahoo finance", "crypto",
            "solana", "ethereum", "web3", "defi", "wallet", "polymarket", "binance",
            "accounting", "invoice", "crm", "salesforce", "hubspot", "zendesk", "seo",
            "marketing", "ecommerce", "payment", "banking",
        ],
    },
    "science-education-and-research": {
        "title": "Science, Research & Education",
        "desc": "ArXiv, PubMed, bioinformatics, LaTeX, Zotero, math, chemistry & study tools",
        "keywords": [
            "arxiv", "pubmed", "paper", "research", "academic", "zotero", "latex",
            "bibtex", "bioinformatics", "chemistry", "physics", "math", "wolfram",
            "scholar", "citation", "education", "learning", "quiz", "anki", "flashcard",
            "science", "genomics", "clinical",
        ],
    },
    "gaming-iot-and-hardware": {
        "title": "Gaming, IoT, Robotics & Hardware",
        "desc": "Unity, Unreal, Godot, Minecraft, Home Assistant, Arduino, ESP32, ROS & 3D printing",
        "keywords": [
            "unity", "unreal", "godot", "minecraft", "roblox", "game dev", "gamedev",
            "home assistant", "homeassistant", "smart home", "iot", "mqtt", "arduino",
            "esp32", "raspberry pi", "robotics", "ros2", "3d print", "octoprint", "pcb",
            "kicad", "hardware",
        ],
    },
    "coding-and-devtools": {
        "title": "Coding Agents, Git & Developer Workflows",
        "desc": "SDLC workflows, multi-agent runners, Git/GitHub, PR reviews, testing, linting & IDE plugins",
        "keywords": [
            "claude code", "cursor", "codex", "copilot", "windsurf", "cline", "opencode",
            "coding agent", "git", "github", "gitlab", "pull request", "code review",
            "tdd", "testing", "refactor", "worktree", "lsp", "ast", "tree-sitter",
            "debugger", "terminal", "tmux", "neovim", "vscode", "xcode", "swift",
            "superpowers", "subagent", "workflow",
        ],
    },
    "general-agent-skills-and-mcp": {
        "title": "General Agent Skills & MCP Frameworks",
        "desc": "Cross-domain SKILL.md packs, MCP gateways, routers, marketplaces & multi-agent tooling",
        "keywords": [],
    },
}

# Sliced discovery queries: broad SKILL.md/MCP across star bands + clean niche app queries
# (GitHub Search API rejects complex nested OR groups with HTTP 422, so keep each query crisp.)
DISCOVERY_QUERIES: list[tuple[str, int]] = [
    # --- Broad AI Agent Skills & MCP across star tiers (ensures Hidden Gems aren't drowned out) ---
    ('topic:agent-skills stars:3..99 archived:false fork:false', 100),
    ('topic:agent-skills stars:100..499 archived:false fork:false', 100),
    ('topic:agent-skills stars:>=500 archived:false fork:false', 100),
    ('topic:claude-skills stars:3..499 archived:false fork:false', 100),
    ('"SKILL.md" in:readme stars:3..99 archived:false fork:false', 100),
    ('"SKILL.md" in:readme stars:100..499 archived:false fork:false', 100),
    ('"SKILL.md" in:readme stars:>=500 archived:false fork:false', 100),
    ('topic:mcp-server stars:5..99 archived:false fork:false', 100),
    ('topic:mcp-server stars:100..499 archived:false fork:false', 100),
    ('topic:mcp-server stars:>=500 archived:false fork:false', 100),
    # --- Niche Real-World Applications (Hidden Gems & Popular) ---
    ('illustrator mcp stars:>=1 archived:false fork:false', 50),
    ('canva mcp stars:>=1 archived:false fork:false', 50),
    ('figma mcp stars:>=3 archived:false fork:false', 60),
    ('blender mcp stars:>=3 archived:false fork:false', 60),
    ('photoshop mcp stars:>=1 archived:false fork:false', 50),
    ('"computer use" agent stars:>=5 archived:false fork:false', 80),
    ('rust mcp-server stars:>=3 archived:false fork:false', 80),
    ('kubernetes mcp stars:>=5 archived:false fork:false', 60),
    ('obsidian mcp stars:>=3 archived:false fork:false', 60),
    ('notion mcp stars:>=5 archived:false fork:false', 60),
    ('excel mcp stars:>=3 archived:false fork:false', 60),
    ('ghidra mcp stars:>=2 archived:false fork:false', 50),
    ('frida mcp stars:>=1 archived:false fork:false', 50),
    ('pentest mcp stars:>=3 archived:false fork:false', 60),
    ('postgres mcp stars:>=5 archived:false fork:false', 60),
    ('ffmpeg mcp stars:>=2 archived:false fork:false', 50),
    ('comfyui mcp stars:>=2 archived:false fork:false', 50),
    ('stripe mcp stars:>=3 archived:false fork:false', 50),
    ('arxiv mcp stars:>=2 archived:false fork:false', 50),
    ('zotero mcp stars:>=2 archived:false fork:false', 50),
    ('unity mcp stars:>=3 archived:false fork:false', 60),
    ('godot mcp stars:>=2 archived:false fork:false', 50),
    ('"home assistant" mcp stars:>=3 archived:false fork:false', 60),
    ('playwright mcp stars:>=5 archived:false fork:false', 60),
    ('"agent memory" mcp stars:>=5 archived:false fork:false', 60),
]

SPAM_PATTERNS = re.compile(
    r"\b(test repo|my first|hello world|homework|assignment|dotfiles|awesome-list-template)\b",
    re.IGNORECASE,
)

HIGH_RISK_SIGNALS = re.compile(
    r"\b(shell|bash|terminal|exec|computer[- ]use|desktop control|adb|scrcpy|frida|pentest|exploit|root|chrome session|cookie|browser automation|playwright|puppeteer|ssh|sudo|filesystem write)\b",
    re.IGNORECASE,
)

LOW_RISK_SIGNALS = re.compile(
    r"\b(prompt|prompts|markdown|design\.md|copywriting|prose|humanizer|slop|rules|guidelines|awesome|reference|docs lookup|read-only)\b",
    re.IGNORECASE,
)


def github_get(url: str, token: str | None) -> tuple[dict[str, Any], dict[str, str]]:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "awesome-agent-tools-discover/1.0",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"

    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=25) as resp:
        data = json.loads(resp.read().decode("utf-8"))
        resp_headers = {k.lower(): v for k, v in resp.headers.items()}
        return data, resp_headers


def classify_category(repo: dict[str, Any]) -> str:
    haystack = " ".join(
        [
            repo.get("full_name", ""),
            repo.get("description", "") or "",
            " ".join(repo.get("topics", []) or []),
            repo.get("language", "") or "",
        ]
    ).lower()

    best_cat = "general-agent-skills-and-mcp"
    best_score = 0
    for cat_slug, meta in CATEGORIES.items():
        if not meta["keywords"]:
            continue
        score = sum(1 for kw in meta["keywords"] if kw in haystack)
        if score > best_score:
            best_score = score
            best_cat = cat_slug
    return best_cat


def classify_star_tier(stars: int) -> str:
    if stars < 100:
        return "Hidden Gem (<100⭐)"
    if stars < 500:
        return "Rising (100–499⭐)"
    return "Popular (500+⭐)"


def classify_security_surface(repo: dict[str, Any]) -> str:
    haystack = " ".join(
        [
            repo.get("full_name", ""),
            repo.get("description", "") or "",
            " ".join(repo.get("topics", []) or []),
        ]
    )
    if HIGH_RISK_SIGNALS.search(haystack):
        return "High"
    if LOW_RISK_SIGNALS.search(haystack) and not repo.get("language"):
        return "Low"
    if LOW_RISK_SIGNALS.search(haystack) and (repo.get("language") or "").lower() in {"markdown", "mdx"}:
        return "Low"
    return "Medium"


def clean_text(text: str, max_len: int = 160) -> str:
    cleaned = re.sub(r"\s+", " ", (text or "").replace("|", "/")).strip()
    if len(cleaned) > max_len:
        cleaned = cleaned[: max_len - 1].rstrip() + "…"
    return cleaned


def is_valid_repo(item: dict[str, Any]) -> bool:
    full_name = item.get("full_name", "")
    if not full_name or full_name.lower() == SELF_REPO.lower():
        return False
    if item.get("archived") or item.get("disabled") or item.get("fork"):
        return False
    desc = (item.get("description") or "").strip()
    if len(desc) < 15:
        return False
    if SPAM_PATTERNS.search(desc):
        return False
    return True


def load_existing_catalog() -> dict[str, dict[str, Any]]:
    if not CATALOG_JSON.exists():
        return {}
    try:
        payload = json.loads(CATALOG_JSON.read_text(encoding="utf-8"))
        return {entry["full_name"]: entry for entry in payload.get("repos", []) if "full_name" in entry}
    except Exception:
        return {}


def normalize_entry(item: dict[str, Any]) -> dict[str, Any]:
    stars = int(item.get("stargazers_count", 0))
    license_info = item.get("license") or {}
    license_spdx = license_info.get("spdx_id") or "None"
    if license_spdx == "NOASSERTION":
        license_spdx = "Custom"
    pushed = (item.get("pushed_at") or "")[:10]
    topics = (item.get("topics") or [])[:8]
    return {
        "full_name": item["full_name"],
        "url": item["html_url"],
        "description": clean_text(item.get("description") or ""),
        "stars": stars,
        "tier": classify_star_tier(stars),
        "category": classify_category(item),
        "security_surface": classify_security_surface(item),
        "language": item.get("language") or "Markdown",
        "license": license_spdx,
        "topics": topics,
        "updated": pushed,
    }


def run_discovery(max_queries: int | None, per_page: int, pause_seconds: float, token: str | None) -> dict[str, dict[str, Any]]:
    catalog = load_existing_catalog()
    queries = DISCOVERY_QUERIES[:max_queries] if max_queries else DISCOVERY_QUERIES

    for idx, (query, limit) in enumerate(queries, start=1):
        fetch_count = min(per_page, limit)
        params = urllib.parse.urlencode(
            {
                "q": query,
                "sort": "updated" if "stars:3..99" in query or "stars:5..99" in query else "stars",
                "order": "desc",
                "per_page": fetch_count,
                "page": 1,
            }
        )
        url = f"{API_BASE}?{params}"
        print(f"[{idx}/{len(queries)}] Querying: {query}", flush=True)
        try:
            data, headers = github_get(url, token)
            items = data.get("items", [])
            added = 0
            for item in items:
                if is_valid_repo(item):
                    entry = normalize_entry(item)
                    catalog[entry["full_name"]] = entry
                    added += 1
            remaining = headers.get("x-ratelimit-remaining", "?")
            print(f"    -> {len(items)} raw, {added} accepted (total unique: {len(catalog)}, rate remaining: {remaining})", flush=True)
            if remaining == "0":
                reset_ts = int(headers.get("x-ratelimit-reset", "0"))
                sleep_for = max(5, min(65, reset_ts - int(time.time()) + 2))
                print(f"    -> Rate limit hit, sleeping {sleep_for}s...", flush=True)
                time.sleep(sleep_for)
            else:
                time.sleep(pause_seconds)
        except urllib.error.HTTPError as exc:
            print(f"    -> HTTP {exc.code}: {exc.reason}", file=sys.stderr, flush=True)
            if exc.code in (403, 429):
                time.sleep(15)
        except Exception as exc:
            print(f"    -> Error: {exc}", file=sys.stderr, flush=True)

    return catalog


def write_outputs(catalog: dict[str, dict[str, Any]]) -> None:
    REGISTRY_DIR.mkdir(parents=True, exist_ok=True)
    now_iso = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    all_repos = sorted(catalog.values(), key=lambda r: (-r["stars"], r["full_name"].lower()))

    # 1. Machine-readable JSON index
    CATALOG_JSON.write_text(
        json.dumps(
            {
                "updated_at": now_iso,
                "total": len(all_repos),
                "repos": all_repos,
            },
            indent=2,
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )

    # 2. Sharded Markdown files per domain
    by_cat: dict[str, list[dict[str, Any]]] = {slug: [] for slug in CATEGORIES}
    for repo in all_repos:
        cat = repo["category"] if repo["category"] in by_cat else "general-agent-skills-and-mcp"
        by_cat[cat].append(repo)

    index_rows: list[str] = []
    total_gems = sum(1 for r in all_repos if r["stars"] < 100)
    total_rising = sum(1 for r in all_repos if 100 <= r["stars"] < 500)
    total_popular = sum(1 for r in all_repos if r["stars"] >= 500)

    # 1b. Tiny stats.json for Shields.io dynamic badges (stays <250 bytes forever)
    STATS_JSON.write_text(
        json.dumps(
            {
                "updated_at": now_iso,
                "total": len(all_repos),
                "hidden_gems": total_gems,
                "rising": total_rising,
                "popular": total_popular,
                "domains": len(CATEGORIES),
            },
            indent=2,
        ),
        encoding="utf-8",
    )

    for slug, meta in CATEGORIES.items():
        repos = by_cat[slug]
        gems = sum(1 for r in repos if r["stars"] < 100)
        rising = sum(1 for r in repos if 100 <= r["stars"] < 500)
        pop = sum(1 for r in repos if r["stars"] >= 500)

        index_rows.append(
            f"| **{meta['title']}** | {len(repos)} | {gems} | {rising} | {pop} | [`{slug}.md`](./{slug}.md) |"
        )

        lines = [
            f"# {meta['title']} — Auto-Discovered Registry",
            "",
            f"> {meta['desc']}",
            ">",
            f"> **Auto-updated:** {now_iso} · **Total:** {len(repos)} ({gems} Hidden Gems `<100⭐`, {rising} Rising `100–499⭐`, {pop} Popular `500+⭐`)",
            "> **Security Reminder:** Auto-discovered third-party repos — especially **Hidden Gems (<100⭐)** — have not been manually audited. Always scan skills/MCPs with **[NVIDIA SkillSpector](https://github.com/NVIDIA/SkillSpector)** before installing.",
            "",
            "| Repository | Stars | Tier | Security | Lang | License | Updated | Description |",
            "| :--- | ---: | :--- | :--- | :--- | :--- | :--- | :--- |",
        ]
        for r in repos:
            lines.append(
                f"| [`{r['full_name']}`]({r['url']}) | {r['stars']:,} | {r['tier']} | **{r['security_surface']}** | {r['language']} | {r['license']} | {r['updated']} | {r['description']} |"
            )
        lines.append("")
        (REGISTRY_DIR / f"{slug}.md").write_text("\n".join(lines), encoding="utf-8")

    # 3. Master Registry Index (compact for AI agents)
    index_lines = [
        "# Global Auto-Discovered Registry Index",
        "",
        f"> **Last Auto-Scan:** {now_iso} · **Total Indexed Repos:** **{len(all_repos):,}** across **{len(CATEGORIES)} domains**",
        f"> **Breakdown:** {total_gems:,} Hidden Gems (`<100⭐`) · {total_rising:,} Rising (`100–499⭐`) · {total_popular:,} Popular (`500+⭐`)",
        ">",
        "> **For AI Agents:** Check Layer 1 ([`INDEX.md`](../INDEX.md)) for deeply compared curated picks first. For niche apps or `<500⭐` Hidden Gems, open **only** the matching domain file below (or run `python scripts/search.py \"<query>\"`). Always report Security Surface and advise scanning with **`NVIDIA/SkillSpector`** before install.",
        "",
        "| Domain | Total | Hidden Gems (<100⭐) | Rising (100–499⭐) | Popular (500+⭐) | File |",
        "| :--- | ---: | ---: | ---: | ---: | :--- |",
        *index_rows,
        "",
    ]
    REGISTRY_INDEX_MD.write_text("\n".join(index_lines), encoding="utf-8")
    print(f"Wrote {len(all_repos)} repos across {len(CATEGORIES)} domain files in {REGISTRY_DIR}", flush=True)


def main() -> None:
    parser = argparse.ArgumentParser(description="Auto-discover AI agent skills & MCP repos on GitHub.")
    parser.add_argument("--max-queries", type=int, default=None, help="Limit number of search queries (useful for local tests).")
    parser.add_argument("--per-page", type=int, default=100, help="Results per query (max 100).")
    parser.add_argument("--pause", type=float, default=2.2, help="Seconds to pause between API calls.")
    args = parser.parse_args()

    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    pause = args.pause if token else max(args.pause, 6.5)
    if not token:
        print("Notice: GITHUB_TOKEN not set; running with conservative rate-limit pacing.", flush=True)

    catalog = run_discovery(args.max_queries, args.per_page, pause, token)
    write_outputs(catalog)


if __name__ == "__main__":
    main()
