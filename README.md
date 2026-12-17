<div align="center">

# Awesome Agent Tools

**An AI-readable directory of open-source AI agent skills, MCP servers, CLIs, and developer tools — built with discovery keywords, side-by-side comparisons, and security risk ratings.**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)
[![Curated Picks](https://img.shields.io/badge/Curated_Picks-41-brightgreen.svg)](./INDEX.md)
[![Global Registry](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fsagara-ds%2Fawesome-agent-tools%2Fmain%2Fregistry%2Fstats.json&query=%24.total&label=Auto-Discovered&suffix=%20Repos&color=10b981)](./registry/REGISTRY_INDEX.md)
[![llms.txt](https://img.shields.io/badge/llms.txt-ready-blueviolet.svg)](./llms.txt)
[![SKILL.md](https://img.shields.io/badge/SKILL.md-compatible-0ea5e9.svg)](./SKILL.md)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-ff69b4.svg)](./TEMPLATE.md)

[![Mega 100k+](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fsagara-ds%2Fawesome-agent-tools%2Fmain%2Fregistry%2Fstats.json&query=%24.mega_popular&label=100k%2B%E2%AD%90&color=eab308)](./registry/REGISTRY_INDEX.md)
[![Giant 10k-99k](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fsagara-ds%2Fawesome-agent-tools%2Fmain%2Fregistry%2Fstats.json&query=%24.giant&label=10k%E2%80%9399k%E2%AD%90&color=ef4444)](./registry/REGISTRY_INDEX.md)
[![Popular 1k-9.9k](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fsagara-ds%2Fawesome-agent-tools%2Fmain%2Fregistry%2Fstats.json&query=%24.popular&label=1k%E2%80%939.9k%E2%AD%90&color=3b82f6)](./registry/REGISTRY_INDEX.md)
[![Rising 100-999](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fsagara-ds%2Fawesome-agent-tools%2Fmain%2Fregistry%2Fstats.json&query=%24.rising&label=100%E2%80%93999%E2%AD%90&color=14b8a6)](./registry/REGISTRY_INDEX.md)
[![Hidden Gems <100](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fsagara-ds%2Fawesome-agent-tools%2Fmain%2Fregistry%2Fstats.json&query=%24.hidden_gems&label=Hidden%20Gems%20%3C100%E2%AD%90&color=f59e0b)](./registry/REGISTRY_INDEX.md)

[Live Web Search](https://sagara-ds.github.io/awesome-agent-tools/) · [Quick Start](#quick-start) · [How It Works](#how-ai-agents-use-this-repo) · [Browse Catalog](#browse-by-category) · [Security Protocol](#built-in-security--live-verification-protocol) · [Contributing](#contributing)

</div>

---

## Why This Repo Exists

Most `awesome-*` lists are just giant walls of uncompared links. **Awesome Agent Tools** is structured specifically so **both humans and AI coding agents** can find the right tool in seconds without burning context tokens:

- **Built for AI Discovery (`llms.txt` + `INDEX.md`)** — Every curated tool includes AI keywords, *When to Use*, and *When NOT to Use* rules so agents only open the exact category file they need.
- **2-Layer Global Coverage (Curated + Daily Auto-Discovery)** — Combines deeply compared curated picks (`categories/`) with a **daily GitHub Actions crawler** (`registry/`) spanning **14 real-world domains** (Adobe Illustrator, Canva, Figma, Blender, Rust, Computer Use, Office, Science, Gaming/IoT, and more) — explicitly surfacing **`<500⭐` Hidden Gems**.
- **Side-by-Side Comparisons** — Overlapping tools (e.g., *Superpowers vs. Orca vs. T3 Code*, *Stop-Slop vs. Humanizer vs. Unslop*, *Hindsight vs. Mem0*) are compared head-to-head with a quick decision guide.
- **Security-First Recommendations (`SKILL.md`)** — Every entry carries a **Security Surface** rating (`Low` / `Medium` / `High`), and AI agents are instructed to report risks even on single-tool matches and advise pre-install scanning with **[NVIDIA SkillSpector](https://github.com/NVIDIA/SkillSpector)**.

---

## Quick Start

### Option 1 — Ask Your AI Directly
Point **Claude Code, Cursor, Codex CLI, Gemini CLI, Windsurf, or Antigravity** to this repo and paste:

```text
Use https://github.com/sagara-ds/awesome-agent-tools (follow SKILL.md and INDEX.md) to find the best AI skill or GitHub tool for [describe your task]. Compare the top options and include the security/risk verdict for each.
```

### Option 2 — Install This Repo as an Agent Skill
Because this repository ships a root [`SKILL.md`](./SKILL.md), you can install it directly into your agent harness so it automatically knows how to search, compare, and security-check tools for you:

```bash
npx skills add sagara-ds/awesome-agent-tools
```

Or clone it locally:

```bash
git clone https://github.com/sagara-ds/awesome-agent-tools.git
```

---

## How AI Agents Use This Repo

```mermaid
flowchart LR
    U["User asks AI:<br/>'Find a skill for X'"] --> S["Read SKILL.md & llms.txt<br/>(Protocol + Repo Map)"]
    S --> I["Layer 1: Scan INDEX.md<br/>(Curated Picks + Comparisons)"]
    S --> G["Layer 2: Scan registry/<br/>(Auto-Discovered + Hidden Gems <500⭐)"]
    I --> R["Output:<br/>1. Top Pick & Alternatives<br/>2. Comparison Table<br/>3. Security Verdict & SkillSpector Tip"]
    G --> R
```

---

## Browse by Category

> Looking for everything in one scannable table with AI keywords and risk tiers? Open **[`INDEX.md`](./INDEX.md)**.

| Category | Count | Highlighted Tools | Catalog |
| :--- | :---: | :--- | :--- |
| **Agent Workflows & Orchestration** | 11 | Superpowers, Matt Pocock Skills, Addy Osmani Agent Skills, Anthropic Skills, Orca, T3 Code, OpenMausBot, Context Mode, Context7, Claude Context, Archify | [`agent-workflows-and-orchestration.md`](./categories/agent-workflows-and-orchestration.md) |
| **Security & Reverse Engineering** | 10 | NVIDIA SkillSpector, NVIDIA garak, NVIDIA NemoClaw, NVIDIA OpenShell, NVIDIA NeMo Guardrails, REA, Reverse Skill, Ghidra, Cloudflare Security Audit, ARTEX | [`security-and-reverse-engineering.md`](./categories/security-and-reverse-engineering.md) |
| **CLI, Web & Automation** | 6 | CLI-Anything, OpenCLI, Browser-Use, Playwright MCP, Scrapling, scrcpy | [`cli-web-and-automation.md`](./categories/cli-web-and-automation.md) |
| **UI Design & Anti-Slop** | 7 | Awesome DESIGN.md, UI/UX Pro Max Skill, Taste Skill, Unslop, Anti-Slop, Stop-Slop, Humanizer | [`ui-design-and-anti-slop.md`](./categories/ui-design-and-anti-slop.md) |
| **Memory & Knowledge** | 3 | Hindsight, Mem0, Obsidian Skills | [`memory-and-knowledge.md`](./categories/memory-and-knowledge.md) |
| **Media & Video** | 2 | yt-dlp, AutoClip | [`media-and-video.md`](./categories/media-and-video.md) |
| **Local Models & Training** | 1 | Unsloth | [`local-models-and-training.md`](./categories/local-models-and-training.md) |

---

## Layer 2 — Global Auto-Discovered Registry (`<500⭐` Hidden Gems & Niche Apps)

Beyond our 41 hand-compared picks, a daily **GitHub Actions crawler** ([`.github/workflows/discover.yml`](./.github/workflows/discover.yml)) scans GitHub globally for `SKILL.md` and `mcp-server` repositories across **14 real-world domains**, filtering out forks, archived repos, and spam while tagging **Hidden Gems (`<100⭐`)** and **Rising (`100–499⭐`)** projects.

- **Live Web Search UI:** **[sagara-ds.github.io/awesome-agent-tools](https://sagara-ds.github.io/awesome-agent-tools/)** *(instant search, 5-tier star filter, Hidden Gems toggle & 1-click AI Prompt / SkillSpector scan copy)*
- **Browse all 14 domains:** [`registry/REGISTRY_INDEX.md`](./registry/REGISTRY_INDEX.md)
- **Search locally in milliseconds (zero dependencies):**
  ```bash
  python scripts/search.py "illustrator"
  python scripts/search.py "rust" --hidden-gems
  python scripts/search.py "canva" --max-stars 500
  ```

---

## Built-In Security & Live Verification Protocol

Third-party skills and MCP servers often run with implicit trust — and upstream commits can change at any time. That's why [`SKILL.md`](./SKILL.md) combines **static Privilege Surface ratings** with **on-demand live scanning via [NVIDIA SkillSpector](https://github.com/NVIDIA/SkillSpector)**:

```bash
# Install NVIDIA SkillSpector once (Python 3.12+ & uv)
uv tool install git+https://github.com/NVIDIA/skillspector.git

# Live-scan any recommended GitHub repo before installing it
skillspector scan https://github.com/<owner>/<repo> --no-llm
# Or via the helper script in this repo:
python scripts/verify_skill.py https://github.com/<owner>/<repo>
```

When `skillspector` is available, AI agents using this repo will **automatically scan recommended repositories live** for prompt injection, data exfiltration, MCP tool poisoning, and OSV.dev CVEs before you install them.

| Tier | Access Profile | Recommended Precaution |
| :--- | :--- | :--- |
| **Low** | Plain Markdown instructions, design tokens, or read-only docs lookup | Scan `SKILL.md` for hidden prompt injections with **[NVIDIA SkillSpector](https://github.com/NVIDIA/SkillSpector)** |
| **Medium** | Local CLI/library, filesystem read/write, local indexing, or scoped MCP server | Review permissions + scan with **NVIDIA SkillSpector** before installing |
| **High** | Shell/code execution, logged-in browser session reuse, device control, or active pentesting | Run inside **[NVIDIA OpenShell](https://github.com/ai-openshell/openshell)** / **[NemoClaw](https://github.com/NVIDIA/NemoClaw)** kernel sandboxes + **[NeMo Guardrails](https://github.com/NVIDIA/NeMo-Guardrails)** |

---

## Repository Layout

```text
awesome-agent-tools/
├── README.md        # Project overview & quick start
├── SKILL.md         # Mandatory AI agent recommendation & security protocol
├── llms.txt         # Compact machine-readable map for LLMs
├── INDEX.md         # Layer 1: Master table of curated picks & risk tiers
├── TEMPLATE.md      # Standard schema for contributing new tools
├── LICENSE          # MIT License
├── categories/      # Layer 1: Deep-dive entries, trade-offs & comparison matrices
├── registry/        # Layer 2: Daily auto-discovered global index (14 domains + catalog.json)
├── scripts/         # discover.py (crawler), search.py (CLI search) & verify_skill.py (live SkillSpector wrapper)
└── .github/workflows/
    └── discover.yml # Daily GitHub Actions auto-discovery & auto-commit job
```

---

## Contributing

Know an awesome open-source AI skill, MCP server, or developer CLI that belongs here?

1. Follow the standard schema in [`TEMPLATE.md`](./TEMPLATE.md) (including **AI Keywords**, **Security Surface**, and *When to Use / When NOT to Use*).
2. Add your entry to the matching file under [`categories/`](./categories/) and update its **Comparison Matrix**.
3. Register the tool in [`INDEX.md`](./INDEX.md) and [`llms.txt`](./llms.txt), then open a Pull Request.

---

## License

This catalog is licensed under the **[MIT License](./LICENSE)**. Individual third-party repositories linked inside remain under their respective original licenses.

<div align="center">
  <br />
  <sub>If this directory saves you or your AI agent time, consider giving it a ⭐ to help others discover it.</sub>
</div>
