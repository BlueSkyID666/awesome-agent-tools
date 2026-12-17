# Agent Workflows & Orchestration

Tools, skill frameworks, workspaces, and plugins that govern **how coding agents plan, run in parallel, manage context, visualize codebases, and report back to humans**.

---

### Superpowers (`obra/superpowers`)
- **GitHub:** https://github.com/obra/superpowers
- **Creator / Maintainer:** Jesse Vincent (`obra`) / Prime Radiant
- **Type:** Agentic Workflow & Skills Framework (`SKILL.md` collection)
- **Keywords (for AI):** `sdlc`, `tdd`, `red-green-refactor`, `planning`, `spec`, `brainstorming`, `git worktree`, `subagent`, `code review`, `workflow discipline`, `coding agent skills`, `prevent code slop`
- **Compatibility:** Claude Code, Cursor, Codex CLI, Gemini CLI, GitHub Copilot CLI, Antigravity, OpenCode
- **Purpose:** Enforces strict software engineering discipline on AI coding agents through structured `SKILL.md` workflows so they plan, test, and review instead of blindly generating code.
- **Built For:** Engineers building production features or complex applications with AI coding agents where correctness, architecture, and test coverage matter.
- **Key Capabilities:**
  - **Brainstorming & Spec First:** Forces the agent to ask clarifying questions and agree on a spec before editing code.
  - **Git Worktree Isolation:** Runs work in isolated branches/worktrees to protect clean test baselines.
  - **Task Decomposition & Subagents:** Breaks plans into 2–5 minute tasks delegated to subagents to prevent context bloat.
  - **Strict TDD:** Rejects implementation code written before a failing test exists.
  - **Two-Stage Code Review:** Checks both spec compliance and code quality before merging.
- **When to Use:**
  - Building complex production features from scratch with high test-coverage requirements.
  - When your coding agent tends to jump straight into editing many files without a clear plan.
- **When NOT to Use:**
  - Quick one-line hotfixes, throwaway prototypes, or exploratory scripts where strict TDD overhead slows you down.

---

### Orca (`stablyai/orca`)
- **GitHub:** https://github.com/stablyai/orca (Web: https://orca.dev)
- **Creator / Maintainer:** StablyAI (MIT License)
- **Type:** Agent Development Environment (ADE) / Multi-Agent Runner
- **Keywords (for AI):** `multi-agent`, `parallel agents`, `git worktree`, `tournament prompts`, `compare models`, `byos`, `diff viewer`, `embedded browser`, `ade`, `coding workspace`
- **Compatibility:** BYOS (Bring Your Own Subscription) — connects to Claude Code, OpenAI Codex, Cursor CLI, Gemini CLI, Cline, Goose, and other CLI agents
- **Purpose:** Lets you run multiple AI coding agents simultaneously in the same repository without merge conflicts, and even pit different agents against each other on the same prompt.
- **Built For:** Power users and developers orchestrating multiple coding tasks in parallel or benchmarking different AI coding CLIs.
- **Key Capabilities:**
  - **Automatic Git Worktrees:** Creates isolated branches and worktrees per agent session to eliminate file collisions.
  - **Tournament Prompts:** Sends the exact same prompt to multiple agents (e.g., Claude Code vs. Codex) in parallel to compare outputs side by side.
  - **Built-in Dev Tools:** Integrated terminal, diff viewer, design mode (embedded browser for UI inspection), and remote/mobile monitoring.
- **When to Use:**
  - Tackling multiple features or bug fixes concurrently with several agents at once.
  - Comparing solutions from 2–3 different models/CLIs on a tough engineering problem.
- **When NOT to Use:**
  - If you only run one sequential agent session at a time or just want a lightweight remote-approval UI (see **T3 Code**).

---

### T3 Code (`pingdotgg/t3code`)
- **GitHub:** https://github.com/pingdotgg/t3code
- **Creator / Maintainer:** Ping Labs / Theo (`pingdotgg`, MIT License)
- **Type:** Control Plane & Cross-Platform GUI for Coding Agents
- **Keywords (for AI):** `control plane`, `coding agent gui`, `remote approval`, `mobile client`, `desktop app`, `electron`, `tailscale`, `t3 connect`, `plan mode`, `supervised mode`, `inline diff`, `pr`
- **Compatibility:** CLI coding agents running locally or on cloud VMs (Desktop Electron app for Windows/macOS/Linux, local Web App, iOS/Android mobile clients)
- **Purpose:** Provides a unified graphical control plane over a Node.js WebSocket server to monitor, steer, and approve CLI coding agents from desktop, web, or mobile.
- **Built For:** Developers running long-lived agent tasks who prefer a clean visual UI and mobile approval over managing many `tmux` terminal tabs.
- **Key Capabilities:**
  - **Multi-Surface Remote Control:** Monitor progress and approve/reject actions from desktop, browser, or phone (supports Tailscale / T3 Connect).
  - **Safety & Visibility Modes:** Real-time tool-call feed, Plan Mode viewer, and switchable Full Access vs. Supervised Mode.
  - **Git Integration:** Isolated branch/worktree per thread, inline diff review, and one-click PR creation.
- **When to Use:**
  - Running long autonomous agent jobs where you want to review plans and grant approvals away from your desk.
  - Replacing messy terminal tabs with a unified visual interface.
- **When NOT to Use:**
  - If your main goal is running competitive parallel agent tournaments (see **Orca**) or managing non-coding personal assistant bots (see **OpenMausBot**).

---

### OpenMausBot (`milind-soni/OpenMausBot`)
- **GitHub:** https://github.com/milind-soni/OpenMausBot
- **Creator / Maintainer:** Milind Soni
- **Type:** Local-First Multi-Bot Desktop Application (Electron/React/TypeScript)
- **Keywords (for AI):** `personal bots`, `byoa`, `bring your own agent`, `local-first`, `desktop app`, `thread memory`, `virtual environment`, `grok bot alternative`, `bot roster`, `assistant manager`
- **Compatibility:** Local CLIs and subscriptions (Claude, Codex, Grok CLIs); macOS, Windows, Linux, plus companion mobile clients
- **Purpose:** A local-first desktop app for chatting with and managing a roster of personalized AI bots, each with its own persona, thread memory, connected apps, and virtual execution environment.
- **Built For:** Users who want an open-source, self-hosted personal bot workspace powered by their existing AI CLIs rather than a vendor-locked cloud SaaS.
- **Key Capabilities:**
  - **Bring Your Own Agents (BYOA):** Runs directly on top of locally installed AI CLIs and subscriptions.
  - **Per-Bot Identity & Memory:** Each bot maintains distinct personality, thread history, tool/app connections, and local filesystem/virtual environment access.
  - **Local-First Privacy:** Conversations, run states, and tool-call logs stay on your own machine.
- **When to Use:**
  - Building a personal roster of specialized bots (research, ops, coding, daily assistant) on top of your local CLI subscriptions.
- **When NOT to Use:**
  - Pure Git-worktree software engineering workflows with inline diffs and PR creation (use **Orca** or **T3 Code** instead).

---

### Orkas (`Orkas-AI/Orkas`)
- **GitHub:** https://github.com/Orkas-AI/Orkas
- **Creator / Maintainer:** Orkas-AI (MIT License)
- **Type:** Desktop App / Multi-Agent Workspace
- **Security Surface:** High (can access local project files, invoke authorized tools, and run supported local coding agents within the configured permissions)
- **Keywords (for AI):** `desktop agent workspace`, `project context`, `agent orchestration`, `specialist coordination`, `Codex`, `local-first`
- **Compatibility:** macOS and Windows desktop builds. Supports configured model providers and supported local coding agents, including Claude Code and Codex, with their own setup.
- **Purpose:** Turn a project goal into research, code changes, and reviewable deliverables. Commander coordinates the relevant specialist agents in a local-first desktop workspace.
- **Built For:** Developers and small teams that need related analysis, implementation and documentation in the same project.
- **Key Capabilities:**
  - Uses project instructions, files and prior context for related tasks.
  - Coordinates specialists for code, research, documents and media through a single conversation.
  - Connects supported model providers and locally installed coding agents.
- **When to Use:**
  - When a repository change also calls for research, documentation or a reviewable status report.
  - When multiple tasks should reuse the same project materials while using different specialists.
- **When NOT to Use:**
  - Choose a terminal-only tool for headless CI or a short standalone shell task.

---

### Context Mode (`mksglu/context-mode`)
- **GitHub:** https://github.com/mksglu/context-mode
- **Creator / Maintainer:** `mksglu`
- **Type:** Context Window Optimization Plugin
- **Keywords (for AI):** `context window`, `token reduction`, `token bloat`, `fts5`, `sqlite`, `bm25`, `sandbox`, `cli output`, `logs`, `dom snapshot`, `context compression`, `local privacy`
- **Compatibility:** Claude Code, Cursor, Codex, Gemini CLI, GitHub Copilot CLI, Qwen Code
- **Purpose:** Intercepts massive raw outputs from CLI commands, logs, API calls, and DOM snapshots and indexes them in a local SQLite FTS5/BM25 sandbox so only relevant snippets enter the agent's context window.
- **Built For:** Developers running long coding sessions who hit context limits, suffer degraded agent reasoning from noisy logs, or want to cut token costs.
- **Key Capabilities:**
  - **95%–98% Token Reduction:** Prevents giant tool outputs (e.g., build logs, GitHub issue dumps, test suites) from consuming 30%+ of the context window.
  - **Deterministic Local Search:** Uses SQLite FTS5 chunking and BM25 ranking with zero extra LLM calls and zero telemetry.
- **When to Use:**
  - Long debugging or refactoring sessions involving verbose logs, large test outputs, or heavy CLI/MCP responses.
- **When NOT to Use:**
  - Short, low-output prompts or when you need persistent cross-session cognitive memory rather than per-session context hygiene (see **Hindsight** in `categories/memory-and-knowledge.md`).

---

### Archify (`tt-a1i/archify`)
- **GitHub:** https://github.com/tt-a1i/archify (Web: https://archify.si)
- **Creator / Maintainer:** `tt-a1i`
- **Type:** Agent Skill (Code-to-Diagram & Architecture Diagnostics)
- **Keywords (for AI):** `architecture diagram`, `codebase visualization`, `sequence diagram`, `erd`, `class diagram`, `data flow`, `dependency cycle`, `tight coupling`, `layer violation`, `pr review`, `onboarding`, `html diagram`
- **Compatibility:** Installed via `npx skills` for Claude Code, Cursor, Codex CLI, OpenCode, GitHub Copilot, Devin (supports JS/TS, Python, Java, Go, Rust, C/C++)
- **Purpose:** Scans a codebase or architecture plan and generates a standalone interactive HTML file containing 10 diagram types plus an automated architecture health diagnosis.
- **Built For:** Engineers onboarding onto undocumented repos, auditing architecture before refactors, or reviewing complex pull requests.
- **Key Capabilities:**
  - **10 Diagram Types:** Architecture, workflow, sequence, data flow, lifecycle, ERD, class diagram, tree, timeline, and waterfall.
  - **Architecture Health Diagnostics:** Detects dependency cycles, tightly coupled modules, high-complexity hotspots, and layer-rule violations.
  - **Interactive Offline Output:** Single self-contained HTML file with light/dark mode, zoomable dependency maps, and rotatable 3D views.
- **When to Use:**
  - Onboarding onto a large or legacy codebase with little documentation.
  - Auditing structural health before a major refactor or reviewing high-impact PRs (`archify-pr`).
- **When NOT to Use:**
  - Designing frontend UI aesthetics before writing code (use **Awesome DESIGN.md** in `categories/ui-design-and-anti-slop.md`).

---

### Matt Pocock Skills (`mattpocock/skills`)
- **GitHub:** https://github.com/mattpocock/skills
- **Creator / Maintainer:** Matt Pocock (`mattpocock`, MIT License)
- **Type:** Practical Engineering Agent Skills Collection (`SKILL.md` from `.agents/`)
- **Security Surface:** Low–Medium (Markdown engineering skills from `.agents/`; scan with `NVIDIA/SkillSpector` before install)
- **Keywords (for AI):** `matt pocock`, `skills`, `real engineers`, `tdd`, `grilling`, `codebase design`, `domain modeling`, `code review`, `typescript`, `planning`, `prd`, `agents directory`, `claude code`, `codex`
- **Compatibility:** Claude Code, Codex, Cursor, Windsurf, Antigravity, and any `.agents/` or `SKILL.md`-compatible coding agent
- **Purpose:** Matt Pocock's battle-tested personal `.agents` skills collection (*"Skills for Real Engineers"*), covering practical workflows like TDD, grilling/stress-testing plans, codebase design, domain modeling, research, and two-axis code reviews.
- **Built For:** Pragmatic software engineers who want crisp, no-nonsense workflow skills extracted from real daily coding-agent usage.
- **Key Capabilities:**
  - **High-Signal Everyday Skills:** Includes modular skills for TDD, plan grilling, deep-module codebase design, domain modeling, and standards+spec code review.
  - **Lightweight & Composable:** Clean, focused `SKILL.md` files that drop straight into `.agents/skills/` without heavy harness lock-in.
- **When to Use:**
  - Wanting pragmatic, standalone engineering skills you can cherry-pick into your `.agents/` directory.
- **When NOT to Use:**
  - If you want an all-in-one strict SDLC harness with automated Git worktree orchestration (compare with **Superpowers**).

---

### Addy Osmani Agent Skills (`addyosmani/agent-skills`)
- **GitHub:** https://github.com/addyosmani/agent-skills (Web: https://skills.addy.ie)
- **Creator / Maintainer:** Addy Osmani
- **Type:** Production Engineering Agent Skills Collection (`SKILL.md`)
- **Security Surface:** Medium (drives local engineering, test verification & shipping workflows; inspect bundled scripts)
- **Keywords (for AI):** `addy osmani`, `agent-skills`, `senior engineer`, `sdlc`, `define`, `plan`, `build`, `verify`, `review`, `ship`, `quality gates`, `anti-rationalization`, `evidence-based`
- **Compatibility:** Claude Code, Cursor, Codex CLI, Windsurf, Antigravity, and other `SKILL.md`-compatible coding agents
- **Purpose:** Encodes senior-engineer workflows, strict quality gates, and evidence-based verification across the entire software lifecycle (Meta → Define → Plan → Build → Verify → Review & Ship).
- **Built For:** Developers and engineering teams who want modular, on-demand engineering skills that emphasize process over prose and non-negotiable verification evidence.
- **Key Capabilities:**
  - **Full Lifecycle Modules:** Separates Meta (skill discovery), Define, Plan, Build, Verify, and Review/Ship into dynamically loaded bundles.
  - **Anti-Rationalization & Evidence Gates:** Prevents agents from hand-waving tests or claiming completion without concrete proof.
- **When to Use:**
  - Wanting battle-tested senior-engineering workflows loaded selectively per lifecycle phase without keeping a giant prompt in context.
- **When NOT to Use:**
  - If you specifically want forced Git-worktree isolation + subagent decomposition + strict Red-Green-Refactor TDD (compare with **Superpowers**).

---

### Anthropic Official Skills (`anthropics/skills`)
- **GitHub:** https://github.com/anthropics/skills
- **Creator / Maintainer:** Anthropic
- **Type:** Official Reference Agent Skills Collection (`SKILL.md`)
- **Keywords (for AI):** `anthropic`, `official skills`, `skill.md`, `skill spec`, `progressive disclosure`, `claude code`, `agent skills`, `reference templates`, `authoring skills`
- **Compatibility:** Claude Code, Cursor, Windsurf, Codex CLI, Antigravity, and any `SKILL.md`-compatible agent
- **Purpose:** Anthropic's official reference repository demonstrating how to design, structure, and package modular `SKILL.md` agent skills using progressive disclosure.
- **Built For:** Developers building their own custom agent skills or looking for official, battle-tested baseline skills.
- **Key Capabilities:**
  - **Canonical `SKILL.md` Patterns:** Shows best practices for triggers, instructions, bundled scripts, and reference assets.
  - **Ready-to-Use Official Skills:** Covers document workflows, coding utilities, and skill authoring patterns.
- **When to Use:**
  - Learning the standard `SKILL.md` format or authoring new custom skills for your team/repo.
- **When NOT to Use:**
  - If you specifically want a full opinionated TDD/SDLC engineering workflow (use **Superpowers**).

---

### Context7 (`upstash/context7`)
- **GitHub:** https://github.com/upstash/context7
- **Creator / Maintainer:** Upstash
- **Type:** Live Documentation MCP Server + CLI (`ctx7`) + SDK
- **Keywords (for AI):** `context7`, `upstash`, `documentation`, `live docs`, `up-to-date docs`, `api reference`, `prevent hallucination`, `version-specific`, `mcp server`, `ctx7`
- **Compatibility:** Claude Code, Cursor, VS Code Copilot, Windsurf, Antigravity, and any MCP client (`@upstash/context7-mcp`)
- **Purpose:** Injects live, version-specific library documentation and code examples directly into coding agents so they stop hallucinating outdated APIs from stale training data.
- **Built For:** Every developer using AI coding assistants with fast-moving frameworks (Next.js, React, Tailwind, Supabase, AI SDKs, etc.).
- **Key Capabilities:**
  - **Dynamic Library Resolution:** Resolves library names to exact documentation IDs and pulls only relevant, current snippets.
  - **Zero Hallucinated Flags/APIs:** Eliminates wasted debugging cycles caused by deprecated methods.
- **When to Use:**
  - Whenever your coding agent works with third-party libraries, SDKs, or recently updated frameworks.
- **When NOT to Use:**
  - Searching your own private codebase (use **Claude Context**) or shrinking massive local CLI logs (use **Context Mode**).

---

### Claude Context (`zilliztech/claude-context`)
- **GitHub:** https://github.com/zilliztech/claude-context
- **Creator / Maintainer:** Zilliz (`zilliztech`)
- **Type:** Semantic Codebase Indexing MCP Server
- **Keywords (for AI):** `claude-context`, `zilliz`, `milvus`, `code search`, `semantic search`, `hybrid search`, `bm25`, `vector index`, `large codebase`, `monorepo`, `mcp server`
- **Compatibility:** Claude Code, Cursor, Cline, Windsurf, and MCP-compatible coding agents
- **Purpose:** Indexes your entire repository into a vector store (Milvus/Zilliz) and exposes hybrid BM25 + dense vector code search via MCP so agents retrieve exact code snippets without blind grepping.
- **Built For:** Engineers working in large repositories or monorepos where standard grep/file reads blow up context windows.
- **Key Capabilities:**
  - **Hybrid Code Retrieval:** Combines semantic similarity with exact keyword (BM25) matching across millions of lines of code.
  - **Lower Token Spend:** Pulls only relevant functions/modules instead of loading entire files.
- **When to Use:**
  - Navigating and querying large, unfamiliar, or multi-service codebases via an AI coding agent.
- **When NOT to Use:**
  - Small repos where built-in grep/glob is instant, or when you need to compress noisy terminal/CLI output rather than search source code (use **Context Mode**).

---

## Comparison Matrix

| Tool | Layer / Primary Focus | Strengths | Trade-offs / Limits | Best Fit |
| :--- | :--- | :--- | :--- | :--- |
| **Superpowers** | Engineering methodology (`SKILL.md`) | Enforces planning, strict TDD, and 2-stage review | Adds process overhead for trivial tasks | High-rigor production feature development |
| **Matt Pocock Skills** | Pragmatic `.agents` skill pack | Battle-tested standalone skills (TDD, grilling, codebase design, code review) | Modular skills rather than a single automated harness | Cherry-picking practical senior-engineer skills |
| **Addy Osmani Agent Skills** | Full-lifecycle engineering skills | Modular Define→Plan→Build→Verify→Ship gates; anti-rationalization | Lighter on automated worktree/subagent orchestration than Superpowers | On-demand senior-engineer workflows & strict verification |
| **Anthropic Official Skills** | Official `SKILL.md` spec & templates | Canonical patterns directly from Anthropic | Reference collection, not a full SDLC harness | Learning/authoring clean custom agent skills |
| **Orca** | Parallel multi-agent workspace | Isolated worktrees, tournament mode, embedded browser | Heavier setup if you only run one agent | Running/comparing multiple coding agents in parallel |
| **T3 Code** | Agent GUI & remote control plane | Desktop/Web/Mobile UI, Tailscale remote approvals, clean diffs | Focused on control UI, not agent methodology | Supervising long-running coding agents from anywhere |
| **OpenMausBot** | Personal multi-bot desktop app | Personalized bot roster, thread memory, local-first BYOA | General bot focus rather than Git/PR engineering tools | Managing specialized local AI assistants |
| **Orkas** | Local-first desktop AI workspace | Commander coordinates specialist work around project files and context | Desktop app and configured models or supported local agents | Projects spanning coding, research and documentation |
| **Context Mode** | CLI/tool output context compressor | Cuts 95%+ token bloat deterministically with SQLite FTS5 | Compresses runtime logs, not external docs or code search | Long coding sessions with noisy logs/CLI outputs |
| **Context7** | Live external library docs (MCP) | Always-current, version-specific API docs | External library docs only, not your private repo | Stopping API hallucinations on modern frameworks |
| **Claude Context** | Semantic codebase search (MCP) | Hybrid BM25 + vector search across huge monorepos | Requires indexing/Milvus setup | Finding relevant code fast in massive repositories |
| **Archify** | Codebase diagramming & audit | 10 interactive HTML diagram types + dependency health checks | Post-code analysis tool; does not orchestrate agents | Onboarding, refactor planning, and PR architecture review |

## Quick Decision Guide for AI
- If the user's coding agent **skips planning/tests and writes messy code** → recommend **Superpowers** (for strict TDD + worktree isolation), **Matt Pocock Skills** (for pragmatic standalone TDD, grilling & design skills), or **Addy Osmani Agent Skills** (for modular Define→Build→Verify→Ship quality gates).
- If the user wants **official `SKILL.md` templates to build their own skills** → recommend **Anthropic Official Skills**.
- If the user wants to **run multiple coding agents in parallel or compare models on the same prompt** → recommend **Orca**.
- If the user wants a **clean GUI + phone/remote approval** for CLI coding agents → recommend **T3 Code**.
- If the user wants a **local desktop roster of personalized AI bots** using existing CLIs → recommend **OpenMausBot**.
- If the user needs **coding, research and written deliverables in one desktop project** → recommend **Orkas** (project context with Commander-led specialist coordination).
- If the user's coding agent **burns tokens on huge CLI logs/outputs** → recommend **Context Mode**.
- If the user's coding agent **hallucinates outdated framework/library APIs** → recommend **Context7**.
- If the user's coding agent **struggles to search a massive monorepo** → recommend **Claude Context**.
- If the user wants to **visualize a codebase's architecture or spot dependency cycles** → recommend **Archify**.
- **Power combo:** Pair **Superpowers** (workflow discipline) + **Context7** (fresh library docs) + **Context Mode** (clean context window) + **Orca** or **T3 Code** (execution & supervision UI).
