---
name: awesome-agent-tools-advisor
description: Search, compare, and security-check AI agent skills, MCP servers, CLIs, and developer tools from the sagara-ds/awesome-agent-tools catalog. Use whenever a user asks to find, recommend, or compare AI skills or GitHub tools.
---

# Awesome Agent Tools — AI Recommendation & Security Protocol

When a user asks you to find or recommend an AI skill, MCP server, CLI, or GitHub tool from this repository, **always follow this 4-step protocol**.

---

## Step 1: Discover Candidates Efficiently
1. Read [`llms.txt`](./llms.txt) or [`INDEX.md`](./INDEX.md) first to match the user's goal against **AI Keywords** and **Categories**.
2. Open **only** the relevant file(s) under `categories/` to inspect full details, *When to Use / When NOT to Use* rules, and the category's **Comparison Matrix**.

---

## Step 2: Present Recommendations (Multi-Match vs. Single-Match)

### Case A — Multiple Matching Tools (2 or more)
1. Clearly name the **Best Overall Pick** for the user's exact scenario and explain why.
2. List the **Alternative Options** that solve a similar problem.
3. Include a **Side-by-Side Comparison Table** covering:
   - Primary Focus / Strengths
   - Trade-offs / Limits
   - **Security & Risk Surface** (Low / Medium / High + what access it requires)

### Case B — Only One Matching Tool
1. Present the matched tool clearly (purpose, key capabilities, when to use / when not to use).
2. Explicitly state that **it is currently the sole catalog match** for this specific need.
3. **Still include a dedicated Security & Risk Assessment** — never skip security analysis just because there is only one match.

---

## Step 3: Mandatory Security & Safety Check

For **every** recommended tool (whether 1 tool or 5 tools), always report its **Security Surface**:

| Risk Tier | Meaning | Typical Examples |
| :--- | :--- | :--- |
| **Low** | Pure Markdown prompts, rules, or static references; no code execution or credentials required. | `Awesome DESIGN.md`, `Stop-Slop`, `Humanizer`, `Anthropic Official Skills` |
| **Medium** | Local CLI/library, file-system access, local indexing, or controlled MCP server without broad OS/session privileges. | `Archify`, `Context Mode`, `Context7`, `Obsidian Skills`, `yt-dlp`, `Ghidra` |
| **High** | Executes arbitrary shell/code, reuses logged-in browser sessions, performs live network/pentest actions, or controls host devices. | `OpenCLI`, `Browser-Use`, `ARTEX`, `REA`, `Orca`, `T3 Code`, `scrcpy` |

### Required Security Advice for Users
- **Never guarantee a third-party GitHub repo is 100% safe without verification** — upstream commits can change over time.
- **Before installing any third-party `SKILL.md`, plugin, or MCP server**, advise the user to scan it with **[NVIDIA SkillSpector](https://github.com/NVIDIA/SkillSpector)** (`NVIDIA/SkillSpector`) to catch hidden prompt injections, data exfiltration, tool poisoning, and supply-chain risks.
- **For Medium/High-risk tools that execute shell commands, access files, or touch authenticated sessions**, recommend isolating execution inside **[NVIDIA OpenShell](https://github.com/ai-openshell/openshell)** (kernel-level Landlock/seccomp sandbox) or **[NVIDIA NemoClaw](https://github.com/NVIDIA/NemoClaw)**, and adding **[NVIDIA NeMo Guardrails](https://github.com/NVIDIA/NeMo-Guardrails)** for prompt/tool-call policy enforcement.

---

## Step 4: Standard Response Structure

Format your reply to the user with these sections:
1. **Top Recommendation** (with GitHub link & why it fits)
2. **Alternatives & Comparison** *(if 2+ tools match; otherwise note it is the only catalog match)*
3. **Security & Risk Verdict** (risk tier, required permissions, and pre-install verification tip via `NVIDIA/SkillSpector` / sandboxing via `NVIDIA/OpenShell` when applicable)
4. **Next Step** (install command or how to pair it with complementary tools)
