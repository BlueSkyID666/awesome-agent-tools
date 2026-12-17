# Memory & Knowledge

Systems and skills for **persistent cognitive agent memory** and **structured human knowledge bases**.

---

### Hindsight (`hindsightai/hindsight`)
- **GitHub:** https://github.com/hindsightai/hindsight
- **Creator / Maintainer:** Vectorize / Hindsight AI (MIT License)
- **Type:** Cognitive Agent Memory System (SDK + MCP Server + Self-Hosted Docker)
- **Keywords (for AI):** `agent memory`, `cognitive memory`, `long-term memory`, `beliefs`, `experiences`, `world facts`, `mental models`, `retain`, `recall`, `reflect`, `mcp`, `hindsight-mcp`, `langgraph`
- **Compatibility:** Python, TypeScript, and Go SDKs; `hindsight-mcp` server for Claude Code, LangGraph, and MCP-compatible agents; self-hostable via Docker
- **Purpose:** Gives AI agents human-like long-term memory that learns from past successes, failures, and user corrections across sessions—going far beyond raw chat-history vector lookup.
- **Built For:** Builders creating long-lived personal assistants, support agents, or autonomous teammates that must remember preferences, past mistakes, and evolving context over weeks or months.
- **Key Capabilities:**
  - **4 Memory Structures:** Separates *World Facts*, *Experiences* (tool failures, user corrections), *Observations & Beliefs* (confidence-weighted as new evidence arrives), and *Mental Models* (synthesized rules).
  - **3 Core Operations:** *Retain* (entity/relation extraction), *Recall* (4-way parallel search: semantic, keyword, entity graph, and time filter + reranking), and *Reflect* (pattern synthesis across memories).
- **When to Use:**
  - Building an agent that needs to get smarter over time across many sessions by remembering user preferences, past errors, and shifting facts.
- **When NOT to Use:**
  - Reading/editing a human-curated folder of Markdown notes (use **Obsidian Skills**) or shrinking noisy CLI output within a single coding session (use **Context Mode** in `categories/agent-workflows-and-orchestration.md`).

---

### Obsidian Skills (`obsidianmd/obsidian-skills`)
- **GitHub:** https://github.com/obsidianmd/obsidian-skills
- **Creator / Maintainer:** Official Obsidian Team (led by CEO Steph Ango / `kepano`)
- **Type:** Official App-Skills Collection (`SKILL.md`)
- **Keywords (for AI):** `obsidian`, `vault`, `second brain`, `markdown`, `wikilinks`, `embeds`, `callouts`, `yaml frontmatter`, `bases`, `json canvas`, `notes`, `knowledge base`, `obsidian cli`
- **Compatibility:** Claude Code, Codex, Cursor, Windsurf, GitHub Copilot, Antigravity, and other `SKILL.md`-compatible agents
- **Purpose:** Teaches AI agents how to read, write, search, and organize Obsidian vaults using valid native Obsidian syntax without corrupting links, metadata, or canvases.
- **Built For:** Researchers, writers, and developers managing a Second Brain, research archive, or project documentation inside Obsidian.
- **Key Capabilities:**
  - **Native Format Mastery:** Properly handles Wikilinks & embeds (`![[]]`), Callouts (`> [!warning]`), YAML Frontmatter, Bases, and JSON Canvas (`.canvas`).
  - **CLI & Headless Support:** Enables agents to search, create, sync, and refactor notes without opening the Obsidian desktop app.
- **When to Use:**
  - Organizing hundreds of daily notes, auto-linking research topics, maintaining project wikis, or generating `.canvas` idea boards in Obsidian.
- **When NOT to Use:**
  - Managing internal, automated agent beliefs and multi-session behavioral memory in a database (use **Hindsight**).

---

### Mem0 (`mem0ai/mem0`)
- **GitHub:** https://github.com/mem0ai/mem0 (MCP: `mem0ai/mem0-mcp`)
- **Creator / Maintainer:** Mem0 AI (Apache-2.0 License)
- **Type:** Drop-In Agent Memory Layer (Python/Node SDK + MCP Server)
- **Keywords (for AI):** `mem0`, `agent memory`, `user preferences`, `personalization`, `long-term memory`, `vector store`, `mcp`, `mem0-mcp`, `python`, `nodejs`, `drop-in memory`
- **Compatibility:** Python (`pip install mem0ai`), Node.js (`npm i mem0ai`), MCP server for Claude Desktop / Cursor, plus broad vector store & LLM provider integrations
- **Purpose:** Provides a lightweight, drop-in memory layer for AI apps and agents that extracts, updates, and retrieves personalized user/session facts without stuffing raw chat logs into prompts.
- **Built For:** App developers who want fast, widely-supported persistent personalization and cross-session memory with minimal setup.
- **Key Capabilities:**
  - **Automatic Fact Updating:** Consolidates and updates memories when user details change instead of duplicating stale entries.
  - **Broad Ecosystem Support:** Works with major vector databases, LLM providers, self-hosted setups, or hosted cloud, plus MCP support.
- **When to Use:**
  - Adding fast, drop-in user personalization and cross-session memory to an AI app or coding assistant.
- **When NOT to Use:**
  - If you specifically need deep cognitive structures (belief confidence, failure-experience reflection, mental models) → consider **Hindsight**; or if you want human-editable local Markdown notes → use **Obsidian Skills**.

---

## Comparison Matrix

| Tool | Who Owns the Knowledge? | Storage Model | Strengths | Trade-offs / Limits | Best Fit |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Hindsight** | The AI agent (cognitive memory) | Database + entity graph + 4-way recall | Separates facts, failure experiences, beliefs & mental models | Richer architecture; heavier than simple KV memory | Autonomous agents that learn from mistakes over months |
| **Mem0** | The AI app / agent (memory layer) | Vector/graph memory via SDK or MCP | Super fast drop-in integration, huge ecosystem, Python/TS/MCP | Less specialized on belief/mental-model reflection | Adding persistent user/agent memory quickly to any app |
| **Obsidian Skills** | The human (local Markdown vault) | Plain `.md` & `.canvas` files on disk | Human-readable, zero vendor lock-in, preserves native Obsidian syntax | Not an automated cognitive memory engine | AI-assisted Second Brain, research notes, and wikis |

## Quick Decision Guide for AI
- **Want deep cognitive agent memory that learns from tool failures and evolves beliefs over time?** → Recommend **Hindsight**.
- **Want the fastest drop-in memory layer (Python/JS/MCP) for user preferences and cross-session facts?** → Recommend **Mem0**.
- **Want an AI agent to safely read, organize, and link a human's Obsidian notes or `.canvas` files?** → Recommend **Obsidian Skills**.
- **Power combo:** Use **Obsidian Skills** for human-facing documentation/notes and **Hindsight** or **Mem0** for the agent's own operational memory.
