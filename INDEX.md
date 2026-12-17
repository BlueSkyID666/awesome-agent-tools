# Master Skill & Tool Index

> **For AI Agents:** Scan the keywords and summaries below to find candidate tools, then open the linked category file for full usage conditions, anti-patterns, and side-by-side comparisons.

Total cataloged tools: **33** across **7 categories**.

---

## 1. Agent Workflows & Orchestration
File: [`categories/agent-workflows-and-orchestration.md`](./categories/agent-workflows-and-orchestration.md)

| Tool | Repo | Type | AI Keywords | Best For |
| :--- | :--- | :--- | :--- | :--- |
| **Superpowers** | `obra/superpowers` | Agent Skills Framework | `sdlc`, `tdd`, `planning`, `spec`, `code review`, `subagent`, `git worktree`, `workflow discipline` | Enforcing strict planning, TDD, and review discipline on coding agents |
| **Anthropic Official Skills** | `anthropics/skills` | Official Skills Reference | `anthropic`, `official skills`, `skill.md`, `progressive disclosure`, `templates`, `authoring skills` | Learning or authoring canonical `SKILL.md` agent skills |
| **Orca** | `stablyai/orca` | Multi-Agent Workspace (ADE) | `multi-agent`, `parallel agents`, `git worktree`, `tournament`, `byos`, `diff viewer`, `coding workspace` | Running multiple coding agents in parallel on isolated worktrees |
| **T3 Code** | `pingdotgg/t3code` | Agent Control Plane / GUI | `gui`, `control plane`, `remote approval`, `mobile`, `desktop`, `tailscale`, `plan mode`, `supervised mode` | Monitoring and approving coding agents from desktop, web, or mobile |
| **OpenMausBot** | `milind-soni/OpenMausBot` | Local Multi-Bot Desktop App | `personal bots`, `byoa`, `local-first`, `desktop app`, `thread memory`, `virtual environment`, `grok bot alternative` | Managing a roster of personalized local AI bots on top of your own CLIs |
| **Context Mode** | `mksglu/context-mode` | Context Optimizer Plugin | `context window`, `token reduction`, `fts5`, `bm25`, `sandbox`, `logs`, `cli output`, `token bloat` | Slashing coding agent token bloat (95%+) by indexing heavy tool outputs locally |
| **Context7** | `upstash/context7` | Live Docs MCP Server + CLI | `context7`, `upstash`, `live docs`, `up-to-date docs`, `api reference`, `prevent hallucination`, `ctx7`, `mcp` | Injecting live, version-specific library documentation into coding agents |
| **Claude Context** | `zilliztech/claude-context` | Semantic Code Search MCP | `claude-context`, `zilliz`, `milvus`, `semantic search`, `bm25`, `monorepo`, `large codebase`, `mcp` | Hybrid BM25 + vector code search across massive repositories |
| **Archify** | `tt-a1i/archify` | Architecture Diagram Skill | `diagrams`, `architecture`, `codebase map`, `erd`, `sequence diagram`, `dependency cycle`, `pr review`, `html` | Generating interactive HTML architecture diagrams and codebase health reports |

---

## 2. UI Design & Anti-Slop
File: [`categories/ui-design-and-anti-slop.md`](./categories/ui-design-and-anti-slop.md)

| Tool | Repo | Type | AI Keywords | Best For |
| :--- | :--- | :--- | :--- | :--- |
| **Awesome DESIGN.md** | `VoltAgent/awesome-design-md` | Design System Prompts | `design system`, `design.md`, `tokens`, `typography`, `color palette`, `frontend`, `ui styling`, `brand guidelines` | Giving coding agents brand-inspired design tokens in plain Markdown |
| **Unslop** | `heydamir/unslop` | UI Overhaul Skill | `unslop`, `ui polish`, `redesign`, `vibecoded`, `frontend`, `spacing`, `typography`, `visual audit` | Running a structured 9-pass visual redesign on AI-looking interfaces |
| **Anti-Slop** | `miqdadbadjuber/anti-slop` | Modular Guardrail Skill Pack | `anti-slop`, `guardrails`, `ui rules`, `code comments`, `copywriting`, `accessibility`, `delivery gate` | Always-on ruleset preventing generic UI, sloppy comments, and cliché copy |
| **Stop-Slop** | `hardikpandya/stop-slop` | Prose Editing Skill | `stop-slop`, `writing`, `prose`, `banned phrases`, `rubric`, `ai tells`, `editing`, `copy` | Removing AI writing clichés using banned-phrase catalogs and a 50-point rubric |
| **Humanizer** | `blader/humanizer` | Prose Humanizing Skill | `humanizer`, `rewrite`, `natural prose`, `ai detection`, `markdown safe`, `editing`, `copywriting` | Rewriting robotic AI text to sound human while preserving code and Markdown |

---

## 3. Security & Reverse Engineering
File: [`categories/security-and-reverse-engineering.md`](./categories/security-and-reverse-engineering.md)

| Tool | Repo | Type | AI Keywords | Best For |
| :--- | :--- | :--- | :--- | :--- |
| **NVIDIA NemoClaw** | `NVIDIA/NemoClaw` | Secure Agent Reference Stack | `nvidia`, `nemoclaw`, `agent security`, `skill security`, `sandboxed skills`, `mcp security`, `openshell`, `zero trust` | Deploying autonomous AI agents and skills securely with declarative YAML & OpenShell |
| **NVIDIA OpenShell** | `ai-openshell/openshell` | Kernel Agent Sandbox Runtime | `nvidia`, `openshell`, `sandbox`, `linux landlock`, `seccomp`, `egress policy`, `credential proxy`, `prompt injection defense` | Kernel-level OS isolation for shell, file, and network calls made by AI agent skills |
| **NVIDIA NeMo Guardrails** | `NVIDIA/NeMo-Guardrails` | Programmable LLM Guardrails | `nvidia`, `nemo guardrails`, `guardrails`, `prompt injection`, `jailbreak`, `pii`, `tool rails`, `rag rails` | Programmable input, output, RAG, and tool-call safety rails for LLM/agent apps |
| **REA (Reverse Engineer Anything)** | `morluto/rea` | MCP Server + Agent Skill | `reverse engineering`, `rea`, `apk`, `ipa`, `electron`, `binary`, `firmware`, `frida`, `decompile`, `pcap` | All-in-one agentic reverse engineering across native, mobile, web, and Electron targets |
| **Ghidra** | `NationalSecurityAgency/ghidra` | Reverse Engineering Suite | `ghidra`, `decompiler`, `disassembler`, `native binary`, `elf`, `pe`, `mach-o`, `assembly`, `malware` | Deep native binary disassembly and C/C++ decompilation |
| **Cloudflare Security Audit Skill** | `cloudflare/security-audit-skill` | Security Audit Skill | `security audit`, `vulnerability`, `code review`, `pr audit`, `adversarial validation`, `appsec`, `ci` | Multi-phase source-code security audits with adversarial false-positive filtering |
| **ARTEX** | `BaaRai/ARTEX` | Autonomous Pentest Platform | `pentest`, `penetration testing`, `autonomous`, `red team`, `mitm proxy`, `exploit`, `web security`, `docker` | Self-hosted, evidence-backed autonomous penetration testing with safety brakes |

---

## 4. CLI, Web & Automation
File: [`categories/cli-web-and-automation.md`](./categories/cli-web-and-automation.md)

| Tool | Repo | Type | AI Keywords | Best For |
| :--- | :--- | :--- | :--- | :--- |
| **CLI-Anything** | `HKUDS/CLI-Anything` | Software-to-CLI Generator | `desktop software`, `blender`, `gimp`, `libreoffice`, `obs`, `cli generator`, `repl`, `json`, `gui automation` | Turning open-source desktop GUI apps into deterministic, agent-ready CLIs |
| **OpenCLI** | `jackwener/OpenCLI` | Websites-to-CLI Bridge | `website cli`, `browser session`, `chrome`, `logged-in`, `twitter`, `reddit`, `youtube`, `no api key` | Wrapping websites into CLI commands by reusing your logged-in Chrome session |
| **Browser-Use** | `browser-use/browser-use` | Autonomous Web Agent + MCP | `browser-use`, `browser automation`, `web agent`, `autonomous browsing`, `fill forms`, `cdp`, `mcp` | Building autonomous LLM agents that complete multi-step browser tasks |
| **Playwright MCP** | `microsoft/playwright-mcp` | Official Browser MCP Server | `playwright`, `playwright-mcp`, `microsoft`, `browser testing`, `ui validation`, `accessibility tree`, `e2e`, `mcp` | Giving coding agents deterministic Playwright browser control for UI testing/debugging |
| **Scrapling** | `D4Vinci/Scrapling` | Python Scraping Framework + MCP | `web scraping`, `crawler`, `spider`, `adaptive parser`, `stealth`, `cloudflare`, `mcp`, `rag` | Adaptive Python scraping and concurrent crawling with anti-bot stealth |
| **scrcpy** | `Genymobile/scrcpy` | Android Screen & Control Tool | `android`, `screen mirroring`, `adb`, `mobile control`, `usb`, `tcp`, `device automation`, `testing` | Low-latency Android display mirroring and keyboard/mouse control over USB/TCP |

---

## 5. Memory & Knowledge
File: [`categories/memory-and-knowledge.md`](./categories/memory-and-knowledge.md)

| Tool | Repo | Type | AI Keywords | Best For |
| :--- | :--- | :--- | :--- | :--- |
| **Hindsight** | `hindsightai/hindsight` | Cognitive Memory Engine + MCP | `agent memory`, `long-term memory`, `beliefs`, `experiences`, `mental models`, `recall`, `reflect`, `mcp` | Giving AI agents persistent, evolving cognitive memory across long sessions |
| **Mem0** | `mem0ai/mem0` | Drop-In Agent Memory Layer | `mem0`, `agent memory`, `user preferences`, `personalization`, `long-term memory`, `vector store`, `mcp` | Fast drop-in cross-session memory layer (Python/JS/MCP) for AI apps and agents |
| **Obsidian Skills** | `obsidianmd/obsidian-skills` | Official App Skills | `obsidian`, `markdown`, `wikilinks`, `canvas`, `frontmatter`, `second brain`, `notes`, `knowledge base` | Reading, editing, and organizing Obsidian vaults with valid native syntax |

---

## 6. Local Models & Training
File: [`categories/local-models-and-training.md`](./categories/local-models-and-training.md)

| Tool | Repo | Type | AI Keywords | Best For |
| :--- | :--- | :--- | :--- | :--- |
| **Unsloth** | `unslothai/unsloth` | Local LLM Training & Inference | `fine-tuning`, `lora`, `qlora`, `local llm`, `gguf`, `ollama`, `vram`, `cuda`, `offline agent` | Fast, low-VRAM local fine-tuning and running local models with coding agents |

---

## 7. Media & Video
File: [`categories/media-and-video.md`](./categories/media-and-video.md)

| Tool | Repo | Type | AI Keywords | Best For |
| :--- | :--- | :--- | :--- | :--- |
| **yt-dlp** | `yt-dlp/yt-dlp` | Media Downloader CLI | `video download`, `youtube`, `audio`, `subtitles`, `transcript`, `ffmpeg`, `cli`, `streaming` | Downloading videos, audio, and subtitles from 1,000+ websites |
| **AutoClip** | `zhouxiaoka/autoclip` | AI Video Clipping Tool + MCP | `video clipping`, `shorts`, `reels`, `tiktok`, `highlights`, `captions`, `opusclip alternative`, `local-first` | Turning long videos or livestreams into captioned vertical shorts locally |
