# Awesome Agent Tools

A curated, AI-readable directory of open-source **AI agent skills, MCP servers, CLIs, and developer tools**.

Every entry includes **AI discovery keywords**, **purpose**, **when to use**, **when not to use**, and **side-by-side comparisons** against similar tools so both humans and AI agents can pick the right tool fast.

---

## How to Use This Repo With Your AI

Point your AI assistant (Claude Code, Cursor, Gemini CLI, Codex, Antigravity, etc.) to this repository and ask:

> *"Check `INDEX.md` (or `llms.txt`) in this repo and recommend the best skill or GitHub tool for [your goal]. Compare the top options and tell me which one fits best."*

### Recommended Lookup Flow for AI Agents
1. Follow the mandatory protocol in [`SKILL.md`](./SKILL.md) (you can also install this repo directly as an agent skill!).
2. Read [`llms.txt`](./llms.txt) or [`INDEX.md`](./INDEX.md) first to match user intent against keywords, categories, and **Security Surface** ratings.
3. Open only the relevant file(s) inside [`categories/`](./categories/) to avoid wasting context tokens.
4. Always present a **Comparison Matrix** when multiple tools match, and **always report the Security & Risk Verdict** (even when only one tool matches), advising users to scan third-party skills/MCPs with **[NVIDIA SkillSpector](https://github.com/NVIDIA/SkillSpector)** before installing.

---

## Repository Structure

```text
.
├── README.md        # Overview and usage instructions
├── SKILL.md         # AI Agent recommendation, comparison & security-check protocol
├── llms.txt         # Compact machine-readable map for AI agents
├── INDEX.md         # Master directory of all 35 tools, keywords & security ratings
├── TEMPLATE.md      # Standard template for adding new skills or tools
└── categories/
    ├── agent-workflows-and-orchestration.md
    ├── ui-design-and-anti-slop.md
    ├── security-and-reverse-engineering.md
    ├── cli-web-and-automation.md
    ├── memory-and-knowledge.md
    ├── local-models-and-training.md
    └── media-and-video.md
```

---

## Categories

| Category | Tools Included | File |
| :--- | :--- | :--- |
| **Agent Workflows & Orchestration** | Superpowers, Anthropic Official Skills, Orca, T3 Code, OpenMausBot, Context Mode, Context7, Claude Context, Archify | [`categories/agent-workflows-and-orchestration.md`](./categories/agent-workflows-and-orchestration.md) |
| **UI Design & Anti-Slop** | Awesome DESIGN.md, Unslop, Anti-Slop, Stop-Slop, Humanizer | [`categories/ui-design-and-anti-slop.md`](./categories/ui-design-and-anti-slop.md) |
| **Security & Reverse Engineering** | NVIDIA SkillSpector, NVIDIA garak, NVIDIA NemoClaw, NVIDIA OpenShell, NVIDIA NeMo Guardrails, REA, Ghidra, Cloudflare Security Audit Skill, ARTEX | [`categories/security-and-reverse-engineering.md`](./categories/security-and-reverse-engineering.md) |
| **CLI, Web & Automation** | CLI-Anything, OpenCLI, Browser-Use, Playwright MCP, Scrapling, scrcpy | [`categories/cli-web-and-automation.md`](./categories/cli-web-and-automation.md) |
| **Memory & Knowledge** | Hindsight, Mem0, Obsidian Skills | [`categories/memory-and-knowledge.md`](./categories/memory-and-knowledge.md) |
| **Local Models & Training** | Unsloth | [`categories/local-models-and-training.md`](./categories/local-models-and-training.md) |
| **Media & Video** | yt-dlp, AutoClip | [`categories/media-and-video.md`](./categories/media-and-video.md) |

---

## Contributing

Want to add a new skill or GitHub repository? Follow the format in [`TEMPLATE.md`](./TEMPLATE.md), add the entry to the appropriate file under `categories/`, update the category's comparison table, and register its keywords in `INDEX.md` and `llms.txt`.

## License

This catalog is licensed under the **MIT License**. Individual third-party repositories listed here remain under their respective original licenses.
