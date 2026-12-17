# Master Skill & Tool Index

> **For AI Agents:** Follow the recommendation and security-check protocol in [`SKILL.md`](./SKILL.md). Scan the keywords and **Security Surface** below, open only the relevant category file(s), always compare alternatives when 2+ tools match, and **always report the Security & Risk Verdict** (even when only 1 tool matches). Recommend scanning third-party skills/MCPs with **`NVIDIA/SkillSpector`** before installation.

Total cataloged tools: **41** across **7 categories**.

---

## 1. Agent Workflows & Orchestration
File: [`categories/agent-workflows-and-orchestration.md`](./categories/agent-workflows-and-orchestration.md)

| Tool | Repo | Type | Security Surface | AI Keywords | Best For |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Superpowers** | `obra/superpowers` | Agent Skills Framework | **Medium** (drives git worktrees & shell tests) | `sdlc`, `tdd`, `planning`, `spec`, `code review`, `subagent`, `git worktree`, `workflow discipline` | Enforcing strict planning, TDD, and review discipline on coding agents |
| **Matt Pocock Skills** | `mattpocock/skills` | Practical Engineering Skills | **Low–Medium** (clean `.agents` Markdown skills; scan with SkillSpector) | `matt pocock`, `skills`, `real engineers`, `tdd`, `grilling`, `codebase design`, `domain modeling`, `code review` | Pragmatic standalone engineering skills straight from a `.agents` directory |
| **Addy Osmani Agent Skills** | `addyosmani/agent-skills` | Production Engineering Skills | **Medium** (modular Define→Build→Verify→Ship skills; inspect scripts) | `addy osmani`, `agent-skills`, `senior engineer`, `sdlc`, `verify`, `quality gates`, `anti-rationalization` | On-demand senior-engineer workflows with non-negotiable verification gates |
| **Anthropic Official Skills** | `anthropics/skills` | Official Skills Reference | **Low** (official `SKILL.md` reference; inspect bundled scripts) | `anthropic`, `official skills`, `skill.md`, `progressive disclosure`, `templates`, `authoring skills` | Learning or authoring canonical `SKILL.md` agent skills |
| **Orca** | `stablyai/orca` | Multi-Agent Workspace (ADE) | **High** (runs multiple parallel coding CLIs with repo/shell access) | `multi-agent`, `parallel agents`, `git worktree`, `tournament`, `byos`, `diff viewer`, `coding workspace` | Running multiple coding agents in parallel on isolated worktrees |
| **T3 Code** | `pingdotgg/t3code` | Agent Control Plane / GUI | **High** (remote control plane for CLI agents; use Supervised Mode) | `gui`, `control plane`, `remote approval`, `mobile`, `desktop`, `tailscale`, `plan mode`, `supervised mode` | Monitoring and approving coding agents from desktop, web, or mobile |
| **OpenMausBot** | `milind-soni/OpenMausBot` | Local Multi-Bot Desktop App | **High** (local filesystem, app connections & virtual env execution) | `personal bots`, `byoa`, `local-first`, `desktop app`, `thread memory`, `virtual environment`, `grok bot alternative` | Managing a roster of personalized local AI bots on top of your own CLIs |
| **Orkas** | `Orkas-AI/Orkas` | Local-First Desktop AI Workspace | **High** (project files, authorized tools and local coding agent execution) | `desktop agent workspace`, `project context`, `agent orchestration`, `specialist coordination`, `Codex`, `local-first` | Coordinating code, research and documents in the same project |
| **Context Mode** | `mksglu/context-mode` | Context Optimizer Plugin | **Medium** (local SQLite FTS5 sandbox; zero telemetry) | `context window`, `token reduction`, `fts5`, `bm25`, `sandbox`, `logs`, `cli output`, `token bloat` | Slashing coding agent token bloat (95%+) by indexing heavy tool outputs locally |
| **Context7** | `upstash/context7` | Live Docs MCP Server + CLI | **Low** (read-only external library documentation lookup) | `context7`, `upstash`, `live docs`, `up-to-date docs`, `api reference`, `prevent hallucination`, `ctx7`, `mcp` | Injecting live, version-specific library documentation into coding agents |
| **Claude Context** | `zilliztech/claude-context` | Semantic Code Search MCP | **Medium** (indexes local repo into vector DB; review cloud vs local store) | `claude-context`, `zilliz`, `milvus`, `semantic search`, `bm25`, `monorepo`, `large codebase`, `mcp` | Hybrid BM25 + vector code search across massive repositories |
| **Archify** | `tt-a1i/archify` | Architecture Diagram Skill | **Medium** (reads local codebase, generates offline HTML) | `diagrams`, `architecture`, `codebase map`, `erd`, `sequence diagram`, `dependency cycle`, `pr review`, `html` | Generating interactive HTML architecture diagrams and codebase health reports |

---

## 2. UI Design & Anti-Slop
File: [`categories/ui-design-and-anti-slop.md`](./categories/ui-design-and-anti-slop.md)

| Tool | Repo | Type | Security Surface | AI Keywords | Best For |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Awesome DESIGN.md** | `VoltAgent/awesome-design-md` | Design System Prompts | **Low** (plain Markdown design tokens; no code execution) | `design system`, `design.md`, `tokens`, `typography`, `color palette`, `frontend`, `ui styling`, `brand guidelines` | Giving coding agents brand-inspired design tokens in plain Markdown |
| **UI/UX Pro Max Skill** | `nextlevelbuilder/ui-ux-pro-max-skill` | Offline Design Intelligence DB | **Low–Medium** (runs local stdlib Python BM25 search; offline) | `ui-ux-pro-max`, `ui styles`, `color palettes`, `font pairings`, `ux guidelines`, `bm25`, `react`, `flutter`, `swiftui` | Searchable offline database of styles, palettes, fonts & UX rules for 22 stacks |
| **Taste Skill** | `Leonxlnx/taste-skill` | Frontend Art-Direction Skill | **Low–Medium** (art-direction rules + optional browser viewport checks) | `taste-skill`, `design-taste-frontend`, `art direction`, `anti-slop ui`, `mobile viewport`, `browser verification` | High-craft editorial frontend design taste with mobile/browser verification |
| **Unslop** | `heydamir/unslop` | UI Overhaul Skill | **Low–Medium** (prompt skill + optional Playwright/FFmpeg helper scripts) | `unslop`, `ui polish`, `redesign`, `vibecoded`, `frontend`, `spacing`, `typography`, `visual audit` | Running a structured 9-pass visual redesign on AI-looking interfaces |
| **Anti-Slop** | `miqdadbadjuber/anti-slop` | Modular Guardrail Skill Pack | **Low** (instruction ruleset; scan with SkillSpector before install) | `anti-slop`, `guardrails`, `ui rules`, `code comments`, `copywriting`, `accessibility`, `delivery gate` | Always-on ruleset preventing generic UI, sloppy comments, and cliché copy |
| **Stop-Slop** | `hardikpandya/stop-slop` | Prose Editing Skill | **Low** (pure Markdown writing rules & rubric; no code execution) | `stop-slop`, `writing`, `prose`, `banned phrases`, `rubric`, `ai tells`, `editing`, `copy` | Removing AI writing clichés using banned-phrase catalogs and a 50-point rubric |
| **Humanizer** | `blader/humanizer` | Prose Humanizing Skill | **Low** (pure Markdown prose-editing instructions; no code execution) | `humanizer`, `rewrite`, `natural prose`, `ai detection`, `markdown safe`, `editing`, `copywriting` | Rewriting robotic AI text to sound human while preserving code and Markdown |

---

## 3. Security & Reverse Engineering
File: [`categories/security-and-reverse-engineering.md`](./categories/security-and-reverse-engineering.md)

| Tool | Repo | Type | Security Surface | AI Keywords | Best For |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **NVIDIA SkillSpector** | `NVIDIA/SkillSpector` | Skill & MCP Security Scanner | **Low** (defensive pre-install static/semantic scanner by NVIDIA) | `nvidia`, `skillspector`, `skill scanner`, `vulnerability scanner`, `prompt injection`, `tool poisoning`, `mcp security`, `osv.dev` | Scanning third-party AI skills & MCP configs for vulnerabilities before install |
| **NVIDIA garak** | `NVIDIA/garak` | LLM Vulnerability Scanner | **Medium** (sends adversarial probes to configured LLM endpoints) | `nvidia`, `garak`, `llm vulnerability scanner`, `red teaming`, `jailbreak`, `prompt injection`, `data leakage`, `toxicity` | Red-teaming LLM endpoints and AI apps before launch |
| **NVIDIA NemoClaw** | `NVIDIA/NemoClaw` | Secure Agent Reference Stack | **Low** (defensive orchestration stack enforcing OpenShell isolation) | `nvidia`, `nemoclaw`, `agent security`, `skill security`, `sandboxed skills`, `mcp security`, `openshell`, `zero trust` | Deploying autonomous AI agents and skills securely with declarative YAML & OpenShell |
| **NVIDIA OpenShell** | `ai-openshell/openshell` | Kernel Agent Sandbox Runtime | **Low** (defensive kernel isolation via Landlock, seccomp & egress proxy) | `nvidia`, `openshell`, `sandbox`, `linux landlock`, `seccomp`, `egress policy`, `credential proxy`, `prompt injection defense` | Kernel-level OS isolation for shell, file, and network calls made by AI agent skills |
| **NVIDIA NeMo Guardrails** | `NVIDIA/NeMo-Guardrails` | Programmable LLM Guardrails | **Low** (defensive policy layer for inputs, outputs, RAG & tool calls) | `nvidia`, `nemo guardrails`, `guardrails`, `prompt injection`, `jailbreak`, `pii`, `tool rails`, `rag rails` | Programmable input, output, RAG, and tool-call safety rails for LLM/agent apps |
| **REA (Reverse Engineer Anything)** | `morluto/rea` | MCP Server + Agent Skill | **High** (invokes native debuggers, Frida & binary tools; isolate untrusted binaries) | `reverse engineering`, `rea`, `apk`, `ipa`, `electron`, `binary`, `firmware`, `frida`, `decompile`, `pcap` | All-in-one agentic reverse engineering across native, mobile, web, and Electron targets |
| **Reverse Skill** | `zhaoxuya520/reverse-skill` | RE & Security Skill Router | **Medium** (Markdown playbooks with scope gates driving local RE tools) | `reverse-skill`, `skill router`, `apk`, `ios`, `frida`, `ida pro`, `radare2`, `encrypted js`, `yara`, `ctf`, `scope gate` | Lightweight Markdown methodology router over your existing local RE/security toolbelt |
| **Ghidra** | `NationalSecurityAgency/ghidra` | Reverse Engineering Suite | **Medium** (static local binary analyzer; run untrusted malware in isolated VM) | `ghidra`, `decompiler`, `disassembler`, `native binary`, `elf`, `pe`, `mach-o`, `assembly`, `malware` | Deep native binary disassembly and C/C++ decompilation |
| **Cloudflare Security Audit Skill** | `cloudflare/security-audit-skill` | Security Audit Skill | **Medium** (reads local repo; deep-dive mode may run sandboxed PoCs) | `security audit`, `vulnerability`, `code review`, `pr audit`, `adversarial validation`, `appsec`, `ci` | Multi-phase source-code security audits with adversarial false-positive filtering |
| **ARTEX** | `BaaRai/ARTEX` | Autonomous Pentest Platform | **High** (active exploitation & MITM proxy; authorized targets only) | `pentest`, `penetration testing`, `autonomous`, `red team`, `mitm proxy`, `exploit`, `web security`, `docker` | Self-hosted, evidence-backed autonomous penetration testing with safety brakes |

---

## 4. CLI, Web & Automation
File: [`categories/cli-web-and-automation.md`](./categories/cli-web-and-automation.md)

| Tool | Repo | Type | Security Surface | AI Keywords | Best For |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **CLI-Anything** | `HKUDS/CLI-Anything` | Software-to-CLI Generator | **High** (generates & executes Python CLIs controlling local desktop apps) | `desktop software`, `blender`, `gimp`, `libreoffice`, `obs`, `cli generator`, `repl`, `json`, `gui automation` | Turning open-source desktop GUI apps into deterministic, agent-ready CLIs |
| **OpenCLI** | `jackwener/OpenCLI` | Websites-to-CLI Bridge | **High** (reuses your logged-in Chrome cookies/sessions; guard against untrusted prompts) | `website cli`, `browser session`, `chrome`, `logged-in`, `twitter`, `reddit`, `youtube`, `no api key` | Wrapping websites into CLI commands by reusing your logged-in Chrome session |
| **Browser-Use** | `browser-use/browser-use` | Autonomous Web Agent + MCP | **High** (autonomous browser navigation, clicking & form submission) | `browser-use`, `browser automation`, `web agent`, `autonomous browsing`, `fill forms`, `cdp`, `mcp` | Building autonomous LLM agents that complete multi-step browser tasks |
| **Playwright MCP** | `microsoft/playwright-mcp` | Official Browser MCP Server | **Medium–High** (controls browser sessions & local/staging apps; official Microsoft repo) | `playwright`, `playwright-mcp`, `microsoft`, `browser testing`, `ui validation`, `accessibility tree`, `e2e`, `mcp` | Giving coding agents deterministic Playwright browser control for UI testing/debugging |
| **Scrapling** | `D4Vinci/Scrapling` | Python Scraping Framework + MCP | **Medium** (local Python HTTP/browser fetcher; respect target site terms) | `web scraping`, `crawler`, `spider`, `adaptive parser`, `stealth`, `cloudflare`, `mcp`, `rag` | Adaptive Python scraping and concurrent crawling with anti-bot stealth |
| **scrcpy** | `Genymobile/scrcpy` | Android Screen & Control Tool | **High** (full ADB input/screen control over connected Android devices) | `android`, `screen mirroring`, `adb`, `mobile control`, `usb`, `tcp`, `device automation`, `testing` | Low-latency Android display mirroring and keyboard/mouse control over USB/TCP |

---

## 5. Memory & Knowledge
File: [`categories/memory-and-knowledge.md`](./categories/memory-and-knowledge.md)

| Tool | Repo | Type | Security Surface | AI Keywords | Best For |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Hindsight** | `hindsightai/hindsight` | Cognitive Memory Engine + MCP | **Medium** (stores persistent user/agent facts in self-hosted DB; protect stored PII) | `agent memory`, `long-term memory`, `beliefs`, `experiences`, `mental models`, `recall`, `reflect`, `mcp` | Giving AI agents persistent, evolving cognitive memory across long sessions |
| **Mem0** | `mem0ai/mem0` | Drop-In Agent Memory Layer | **Medium** (stores persistent user memories locally or in cloud; review data residency) | `mem0`, `agent memory`, `user preferences`, `personalization`, `long-term memory`, `vector store`, `mcp` | Fast drop-in cross-session memory layer (Python/JS/MCP) for AI apps and agents |
| **Obsidian Skills** | `obsidianmd/obsidian-skills` | Official App Skills | **Medium** (official Obsidian skill; reads/edits local Markdown vault files) | `obsidian`, `markdown`, `wikilinks`, `canvas`, `frontmatter`, `second brain`, `notes`, `knowledge base` | Reading, editing, and organizing Obsidian vaults with valid native syntax |

---

## 6. Local Models & Training
File: [`categories/local-models-and-training.md`](./categories/local-models-and-training.md)

| Tool | Repo | Type | Security Surface | AI Keywords | Best For |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Unsloth** | `unslothai/unsloth` | Local LLM Training & Inference | **Medium** (runs local Python/CUDA code & downloads model weights; high privacy once offline) | `fine-tuning`, `lora`, `qlora`, `local llm`, `gguf`, `ollama`, `vram`, `cuda`, `offline agent` | Fast, low-VRAM local fine-tuning and running local models with coding agents |

---

## 7. Media & Video
File: [`categories/media-and-video.md`](./categories/media-and-video.md)

| Tool | Repo | Type | Security Surface | AI Keywords | Best For |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **yt-dlp** | `yt-dlp/yt-dlp` | Media Downloader CLI | **Medium** (widely trusted CLI; downloads external media & invokes FFmpeg) | `video download`, `youtube`, `audio`, `subtitles`, `transcript`, `ffmpeg`, `cli`, `streaming` | Downloading videos, audio, and subtitles from 1,000+ websites |
| **AutoClip** | `zhouxiaoka/autoclip` | AI Video Clipping Tool + MCP | **Medium** (local FFmpeg processing + LLM API key + MCP server) | `video clipping`, `shorts`, `reels`, `tiktok`, `highlights`, `captions`, `opusclip alternative`, `local-first` | Turning long videos or livestreams into captioned vertical shorts locally |
