# Security & Reverse Engineering

Tools, MCP servers, skills, scanners, sandboxes, and platforms for **AI skill vulnerability scanning, agent runtime security, guardrails, binary reverse engineering, source-code security auditing, and autonomous penetration testing**.

---

### NVIDIA SkillSpector (`NVIDIA/SkillSpector`)
- **GitHub:** https://github.com/NVIDIA/SkillSpector
- **Creator / Maintainer:** NVIDIA
- **Type:** AI Agent Skill & MCP Security Scanner
- **Keywords (for AI):** `nvidia`, `skillspector`, `skill scanner`, `vulnerability scanner`, `agent skill security`, `prompt injection`, `data exfiltration`, `tool poisoning`, `mcp security`, `supply chain`, `osv.dev`, `pre-install scan`, `owasp mcp`
- **Compatibility:** Scans `SKILL.md` bundles, plugins, extensions, and MCP configurations for Claude Code, Codex CLI, Gemini CLI, Cursor, and other agent harnesses
- **Purpose:** Statically and semantically scans third-party AI agent skills, plugins, and MCP configurations *before installation* to detect hidden prompt injections, data exfiltration, tool poisoning, overbroad permissions, and vulnerable dependencies.
- **Built For:** Developers, security teams, and any user installing third-party AI skills or MCP servers who wants to verify whether a skill is safe before trusting it.
- **Key Capabilities:**
  - **Multi-Stage Static + Semantic Analysis:** Catches subtle plain-English prompt injections hidden inside Markdown `SKILL.md` files that traditional code scanners miss.
  - **MCP & Supply-Chain Checks:** Flags MCP tool poisoning, excessive privilege requests, and known package vulnerabilities via OSV.dev lookups.
- **When to Use:**
  - **Before installing any third-party agent skill, plugin, or MCP server** from GitHub or a community registry.
  - Auditing your own organization's internal skill library in CI.
- **When NOT to Use:**
  - Runtime OS isolation while a skill is actively executing (pair with **NVIDIA OpenShell**) or probing a base LLM endpoint for jailbreaks (use **NVIDIA garak**).

---

### NVIDIA garak (`NVIDIA/garak`)
- **GitHub:** https://github.com/NVIDIA/garak
- **Creator / Maintainer:** NVIDIA (Apache-2.0 License)
- **Type:** LLM Vulnerability Scanner & Red-Teaming Framework
- **Keywords (for AI):** `nvidia`, `garak`, `llm vulnerability scanner`, `red teaming`, `jailbreak`, `prompt injection`, `hallucination`, `data leakage`, `toxicity`, `model security`, `probe`
- **Compatibility:** Python CLI (`garak`) supporting OpenAI, Anthropic, Hugging Face, Ollama, NIM, and custom REST LLM endpoints
- **Purpose:** Acts like `nmap` / Metasploit for Large Language Models—systematically probing LLM endpoints and apps for jailbreaks, prompt injections, data leakage, toxicity, and hallucinations.
- **Built For:** AI security engineers and ML teams red-teaming LLM models or AI applications before production launch.
- **Key Capabilities:**
  - **Broad Probe Library:** Runs hundreds of automated adversarial attacks across prompt injection, encoding bypasses, hallucination, and leakage categories.
  - **Reproducible Reports:** Outputs structured hitlogs and HTML/JSON reports for security sign-off.
- **When to Use:**
  - Stress-testing an LLM endpoint, fine-tuned model, or AI app wrapper before deploying to users.
- **When NOT to Use:**
  - Scanning a `SKILL.md` folder or MCP config for malicious instructions (use **NVIDIA SkillSpector**).

---

### NVIDIA NemoClaw (`NVIDIA/NemoClaw`)
- **GitHub:** https://github.com/NVIDIA/NemoClaw
- **Creator / Maintainer:** NVIDIA
- **Type:** Secure AI Agent Reference Stack & Orchestration Blueprint
- **Keywords (for AI):** `nvidia`, `nemoclaw`, `agent security`, `skill security`, `sandboxed skills`, `mcp security`, `openshell`, `yaml config`, `enterprise agents`, `zero trust`, `openclaw`, `hermes`
- **Compatibility:** Orchestrates OpenClaw, Hermes, LangChain Deep Agents, modular agent skills, and MCP servers on top of NVIDIA OpenShell
- **Purpose:** NVIDIA's open-source reference stack for deploying "always-on" autonomous AI agents and third-party skills safely in enterprise environments with managed inference and declarative YAML security configs.
- **Built For:** Platform teams and developers running autonomous agents with third-party skills/MCP tools who need out-of-the-box sandboxing and policy enforcement.
- **Key Capabilities:**
  - **Unified YAML Agent Configs:** Declares model routing, skill permissions, and API integrations in one auditable configuration.
  - **Built-In OpenShell Integration:** Runs agent skills and MCP tool calls inside zero-trust kernel sandboxes automatically.
- **When to Use:**
  - Deploying autonomous agents that execute third-party skills or shell/MCP tools and need production-grade isolation out of the box.
- **When NOT to Use:**
  - If you only need conversational/prompt-level safety checks without full OS sandboxing (use **NVIDIA NeMo Guardrails**) or only need the bare sandbox runtime without NemoClaw's stack (use **NVIDIA OpenShell**).

---

### NVIDIA OpenShell (`ai-openshell/openshell`)
- **GitHub:** https://github.com/ai-openshell/openshell
- **Creator / Maintainer:** NVIDIA / OpenShell
- **Type:** Kernel-Level AI Agent Sandbox Runtime
- **Keywords (for AI):** `nvidia`, `openshell`, `sandbox`, `agent isolation`, `skill sandbox`, `linux landlock`, `seccomp`, `egress policy`, `credential proxy`, `zero trust`, `prompt injection defense`
- **Compatibility:** Linux kernel runtime (Landlock + seccomp) for any AI agent executing shell commands, code, skills, or MCP servers
- **Purpose:** Isolates AI agent execution at the OS kernel level so that even if a skill is compromised or an agent falls for a prompt injection, it cannot touch unauthorized host files, credentials, or network endpoints.
- **Built For:** Security engineers and agent builders who want hard OS-level boundaries around untrusted or high-privilege agent skills.
- **Key Capabilities:**
  - **Kernel-Level Isolation:** Enforces filesystem restrictions via **Linux Landlock** and system-call filtering via **seccomp** profiles.
  - **L7 Network Egress & Credential Proxying:** Restricts outbound traffic to approved domains and proxies API keys (`inference.local`) so raw secrets never enter the agent's environment.
- **When to Use:**
  - Hardening any autonomous coding or operations agent that runs shell commands, edits files, or invokes external skills/MCP tools.
- **When NOT to Use:**
  - Filtering toxic outputs or prompt-level jailbreaks before tool execution (pair with **NVIDIA NeMo Guardrails**).

---

### NVIDIA NeMo Guardrails (`NVIDIA/NeMo-Guardrails`)
- **GitHub:** https://github.com/NVIDIA/NeMo-Guardrails
- **Creator / Maintainer:** NVIDIA (Apache-2.0 License)
- **Type:** Programmable LLM & Agent Safety Guardrails Toolkit
- **Keywords (for AI):** `nvidia`, `nemo guardrails`, `guardrails`, `prompt injection`, `jailbreak defense`, `pii`, `tool rails`, `rag rails`, `colang`, `llm safety`, `policy enforcement`
- **Compatibility:** Python toolkit compatible with OpenAI, Anthropic, Hugging Face, LangChain, and custom agentic workflows
- **Purpose:** Adds programmable safety, security, and behavioral rails to the cognitive and conversational layer of LLM and agent apps—intercepting inputs, outputs, RAG context, and tool calls before execution.
- **Built For:** AI application engineers needing deterministic policy checks on what an agent can say, retrieve, or call.
- **Key Capabilities:**
  - **Input & Output Rails:** Blocks jailbreaks, prompt injections, toxic responses, and PII leaks.
  - **Tool & RAG Rails:** Validates proposed tool/skill invocations against business rules and ensures RAG answers stay grounded in evidence.
- **When to Use:**
  - Enforcing strict topic, compliance, PII, or tool-call approval policies in customer-facing or enterprise AI agents.
- **When NOT to Use:**
  - Hard OS-level filesystem/network isolation for shell-executing agents (pair with **NVIDIA OpenShell** / **NemoClaw**).

---

### REA — Reverse Engineer Anything (`morluto/rea`)
- **GitHub:** https://github.com/morluto/rea (npm: `rea-agents`)
- **Creator / Maintainer:** `morluto`
- **Type:** MCP Server + CLI + Agent Skill (`SKILL.md`)
- **Keywords (for AI):** `reverse engineering`, `rea`, `binary analysis`, `decompile`, `apk`, `ipa`, `electron`, `mach-o`, `elf`, `pe`, `firmware`, `frida`, `pcap`, `har`, `runtime tracing`, `reconstruction`
- **Compatibility:** Claude Code, Cursor, Codex, Windsurf, Antigravity, and other MCP-compatible coding agents
- **Purpose:** Bridges AI coding agents with reverse-engineering toolchains (static + runtime) to inspect, decompile, compare, and reconstruct native, mobile, managed, Electron, web, and firmware targets.
- **Built For:** Security researchers, reverse engineers, and developers analyzing shipped artifacts or binaries without source code.
- **Key Capabilities:**
  - **Broad Target Coverage:** Native binaries (PE, ELF, Mach-O), .NET/managed apps, Electron/JS bundles, Android APKs, iOS IPAs, firmware images, and network captures (PCAP/HAR).
  - **Tool Wrapping & Runtime Observation:** Integrates with tools like Ghidra, Frida, Rizin, GDB, and ADB under one unified MCP interface.
  - **Closed-Loop Reconstruction:** Guides agents through decompiling, tracking unknowns, rebuilding logic, and verifying behavior against runtime evidence.
- **When to Use:**
  - Analyzing or reconstructing compiled/packaged apps (APK, Electron, native binaries, firmware) directly from an AI agent.
  - Comparing two versions of a shipped binary/bundle to find behavioral changes.
- **When NOT to Use:**
  - Ordinary source-code architecture analysis where you already have the full repository (use normal code tools or **Archify**).

---

### Reverse Skill (`zhaoxuya520/reverse-skill`)
- **GitHub:** https://github.com/zhaoxuya520/reverse-skill
- **Creator / Maintainer:** `zhaoxuya520`
- **Type:** Cybersecurity & Reverse-Engineering Skill Router Pack (`SKILL.md` collection)
- **Security Surface:** Medium (pure Markdown routing rules & methodology playbooks with explicit scope/authorization gates; orchestrates user's local security tools)
- **Keywords (for AI):** `reverse-skill`, `skill router`, `reverse engineering`, `apk`, `ios`, `frida`, `ida pro`, `radare2`, `binary ninja`, `encrypted js`, `yara`, `malware`, `firmware`, `ctf`, `scope gate`, `pentest workflow`
- **Compatibility:** Claude Code, Cursor, Cline, Codex CLI, TypingMind, and other `SKILL.md`-compatible agents
- **Purpose:** Acts as an intelligent Markdown skill router and methodology library that teaches AI agents *which* reverse-engineering or security tools to run—and in what exact order—across APK/iOS, binaries, obfuscated JS, malware, firmware, and authorized pentests.
- **Built For:** Security researchers, CTF players, and reverse engineers who already have local tools (Frida, IDA, Radare2, etc.) and want disciplined routing, scope gates, and structured evidence reports.
- **Key Capabilities:**
  - **Target-Aware Routing Core:** Routes targets (stripped binaries, APKs, encrypted frontend JS, YARA/malware, GraphQL/API, IoT firmware) to specialized `SKILL.md` playbooks.
  - **Built-In Scope & Safety Gates:** Blocks live testing until authorization, network profiles, and scope boundaries are explicitly set, and outputs structured field journals.
- **When to Use:**
  - Wanting a lightweight, Markdown-only methodology router on top of your own local RE/security toolbelt without installing a heavy MCP server.
- **When NOT to Use:**
  - If you want an integrated MCP server that programmatically executes decompilers/Frida/ADB/Rizin directly for the agent (use **REA** — or pair **Reverse Skill** + **REA**).

---

### Ghidra (`NationalSecurityAgency/ghidra`)
- **GitHub:** https://github.com/NationalSecurityAgency/ghidra
- **Creator / Maintainer:** National Security Agency (NSA, Apache-2.0 License)
- **Type:** Open-Source Software Reverse Engineering (SRE) Suite
- **Keywords (for AI):** `ghidra`, `decompiler`, `disassembler`, `native binary`, `assembly`, `pseudocode`, `c decompilation`, `malware analysis`, `elf`, `pe`, `mach-o`, `firmware`, `scripting`
- **Compatibility:** Cross-platform desktop & headless Java tool (Windows, macOS, Linux); can be integrated into AI workflows via headless scripts or MCP bridges like **REA**
- **Purpose:** Industry-standard open-source reverse engineering framework featuring a powerful multi-architecture disassembler and decompiler that converts machine code into readable C-like pseudocode.
- **Built For:** Malware analysts, vulnerability researchers, and firmware/native binary reverse engineers.
- **Key Capabilities:**
  - **Multi-Architecture Decompiler:** Supports x86, x64, ARM, AArch64, MIPS, PowerPC, RISC-V, and more out of the box.
  - **Headless & Scriptable:** Automate batch analysis via Java/Python scripts or pair with MCP servers.
  - **Collaborative & Free:** Full-featured alternative to commercial tools like IDA Pro / Binary Ninja.
- **When to Use:**
  - Deep manual or scripted static analysis of native compiled binaries, firmware, or malware.
  - As the underlying decompiler backend when pairing with an agentic bridge like **REA**.
- **When NOT to Use:**
  - Analyzing web/Electron JS bundles or high-level Android resources alone, or when you want an out-of-the-box AI agent workflow without configuring bridges (use **REA**).

---

### Cloudflare Security Audit Skill (`cloudflare/security-audit-skill`)
- **GitHub:** https://github.com/cloudflare/security-audit-skill
- **Creator / Maintainer:** Cloudflare (MIT License)
- **Type:** Multi-Phase Security Audit Agent Skill
- **Keywords (for AI):** `security audit`, `vulnerability review`, `appsec`, `code audit`, `pr review`, `diff review`, `adversarial validation`, `false positive reduction`, `ci security`, `sast`
- **Compatibility:** `npx skills add cloudflare/security-audit-skill --skill security-audit` (Claude Code, Codex, OpenCode, Pi, Antigravity)
- **Purpose:** Turns an AI coding agent into a structured, multi-phase source-code security auditor that actively challenges its own findings to minimize false positives.
- **Built For:** Security engineers and developers auditing codebases, APIs, services, or pull requests before shipping.
- **Key Capabilities:**
  - **Hunter + Adversarial Validator Pattern:** One pass hunts for vulnerabilities while an independent validator pass attempts to disprove each finding.
  - **Multiple Audit Modes:** Full codebase audit (outputs ranked `FINAL-REPORT.md`), focused PR/diff reviews for CI, and deep-dive exploitation verification.
  - **File-Based State Ledgers:** Externalizes audit progress so long scans survive context limits and skip unchanged files on re-runs.
- **When to Use:**
  - Reviewing a codebase, API, CLI, or PR for real security vulnerabilities with high signal-to-noise ratio.
- **When NOT to Use:**
  - Black-box live penetration testing against running infrastructure (use **ARTEX**) or analyzing compiled binaries without source code (use **REA** / **Ghidra**).

---

### ARTEX (`BaaRai/ARTEX`)
- **GitHub:** https://github.com/BaaRai/ARTEX
- **Creator / Maintainer:** `BaaRai` / community continuation of `Autumn-27` (AGPL-3.0 License)
- **Type:** Self-Hosted Autonomous Penetration Testing Platform (Go + Next.js + PostgreSQL + Docker)
- **Keywords (for AI):** `pentest`, `penetration testing`, `autonomous red team`, `mitm proxy`, `exploit verification`, `evidence-backed`, `asset graph`, `web security`, `docker`, `self-hosted`, `ollama`
- **Compatibility:** Model-agnostic (Anthropic, OpenAI-compatible APIs, local Ollama); deployed via Docker Compose with a web UI
- **Purpose:** An LLM-driven autonomous penetration testing platform that decomposes security goals into iterative tool executions and binds every finding to captured network/HTTP evidence.
- **Built For:** Authorized penetration testers, red teams, and AppSec engineers testing live web apps and staging environments.
- **Key Capabilities:**
  - **Closed-Loop Goal Decomposition:** Breaks high-level pentest objectives into worker-agent tasks and tracks progress via a Shared Asset Graph and Per-Task Exploration Graph.
  - **Evidence-Backed Reporting:** Captures exact HTTP requests/responses via an integrated recording MITM proxy and browser extension.
  - **Built-In Safety Brakes:** Human-in-the-loop approval gates, command-prefix restrictions, scope/deny lists, token/turn caps, and target noise governors.
- **When to Use:**
  - Authorized dynamic penetration testing against live or staging targets where reproducible HTTP/exploit evidence is required.
- **When NOT to Use:**
  - Static source-code review (use **Cloudflare Security Audit Skill**) or offline binary reverse engineering (use **REA** / **Ghidra**). Never run against systems without explicit authorization.

---

## Comparison Matrix

### AI Agent Security, Scanning & Sandboxing
| Tool | Protection Layer | Mechanism | Strengths | Trade-offs / Limits | Best Fit |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **NVIDIA SkillSpector** | Pre-install skill & MCP scanning | Static rules + LLM semantic scan + OSV.dev | Catches hidden prompt injections & MCP tool poisoning in `SKILL.md` | Pre-install scanner; does not sandbox runtime execution | Checking if a third-party AI skill/MCP is safe before installing |
| **NVIDIA garak** | LLM / model red-teaming | Automated adversarial probe suite | Comprehensive jailbreak, injection, and leakage testing | Tests LLM endpoints, not skill folders or OS sandboxes | Red-teaming LLM models & AI apps before launch |
| **NVIDIA NemoClaw** | Full secure agent stack | Orchestration + YAML configs + OpenShell | Turnkey secure stack for running skills & MCP tools | Opinionated reference stack | Deploying always-on agents securely out of the box |
| **NVIDIA OpenShell** | OS / runtime isolation | Linux Landlock, seccomp, L7 egress & secret proxy | Hard kernel-level blast-radius containment | Linux kernel focus; doesn't filter LLM prose | Sandboxing shell/code-executing skills & MCP tools |
| **NVIDIA NeMo Guardrails** | Prompt / tool-call policy layer | Programmable Input, Output, RAG, and Tool Rails | Stops jailbreaks, PII leaks, and bad tool calls | Software-layer check; not an OS sandbox | Policy & safety enforcement for LLM/agent apps |

### Reverse Engineering, Auditing & Pentesting
| Tool | Target Type | Analysis Mode | Strengths | Trade-offs / Limits | Best Fit |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **REA** | Shipped artifacts (Native, APK, Electron, Web, Firmware) | Static + Runtime (via MCP) | Unified AI-native MCP server executing tools directly | Requires underlying RE dependencies for some targets | Agent-driven reverse engineering & reconstruction |
| **Reverse Skill** | Native, APK/iOS, encrypted JS, malware, firmware, CTFs | Markdown skill router & playbooks | Lightweight, tool-agnostic methodology + strict scope gates | Instruction/routing layer only; relies on your installed tools | Guiding agents cleanly across an existing local RE toolbelt |
| **Ghidra** | Native compiled binaries & firmware | Static disassembly & decompilation | Best-in-class free C decompiler & architecture support | Not AI-native by itself; steep manual learning curve | Deep native binary/malware decompilation |
| **Cloudflare Security Audit** | Source code repos & PR diffs | Static + adversarial agent validation | Low false positives, ledger-backed long audits, CI-friendly | Requires source code; not a live network pentester | Pre-release codebase & PR security reviews |
| **ARTEX** | Live web apps & networked targets | Dynamic autonomous pentesting | MITM evidence capture, asset graphs, strict safety brakes | Self-hosted Docker stack; for authorized live testing only | Autonomous black-box / gray-box penetration testing |

## Quick Decision Guide for AI
- **Want to scan a third-party AI skill (`SKILL.md`), plugin, or MCP server for vulnerabilities/prompt injection BEFORE installing it?** → Recommend **NVIDIA SkillSpector**.
- **Want to red-team an LLM model or endpoint for jailbreaks and leakage?** → Recommend **NVIDIA garak**.
- **Want to sandbox untrusted or high-privilege AI agent skills at the OS level?** → Recommend **NVIDIA OpenShell** (runtime) or **NVIDIA NemoClaw** (full stack).
- **Want to block prompt injections, PII leaks, or unauthorized tool calls at the LLM layer?** → Recommend **NVIDIA NeMo Guardrails** (pair with **OpenShell** for defense-in-depth).
- **No source code, need an AI agent to reverse engineer an APK, Electron app, binary, or firmware?** → Recommend **REA** (integrated MCP execution) or **Reverse Skill** (lightweight Markdown methodology router over your existing local RE tools).
- **Need a standalone, deep native C/C++ decompiler?** → Recommend **Ghidra** (or pair **Ghidra + REA**).
- **Have source code and want a low-noise security review of a repo or PR?** → Recommend **Cloudflare Security Audit Skill**.
- **Testing a live/staging app with authorized penetration testing and need captured HTTP proof?** → Recommend **ARTEX**.
