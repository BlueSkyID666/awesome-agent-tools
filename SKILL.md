---
name: awesome-agent-tools-advisor
description: Search, compare, and security-check AI agent skills, MCP servers, CLIs, and developer tools from the sagara-ds/awesome-agent-tools catalog. Use whenever a user asks to find, recommend, or compare AI skills or GitHub tools.
---

# Awesome Agent Tools — AI Recommendation & Security Protocol

When a user asks you to find or recommend an AI skill, MCP server, CLI, or GitHub tool from this repository, **always follow this 4-step protocol**.

---

## Step 1: Discover Candidates Efficiently (2-Layer Lookup)
1. **Layer 1 — Curated Picks:** Read [`llms.txt`](./llms.txt) or [`INDEX.md`](./INDEX.md) first to match the user's goal against curated tools, **AI Keywords**, and **Security Surface** ratings, then open **only** the relevant file(s) under `categories/`.
2. **Layer 2 — Global Auto-Discovered Registry (1,000+ repos & `<500⭐` Hidden Gems):** If the user asks for a **niche application** (e.g., Adobe Illustrator, Canva, Blender, Rust, Home Assistant, Zotero, Unity, etc.), asks specifically for **hidden gems (<500 stars)**, or no curated match exists in Layer 1, check [`registry/REGISTRY_INDEX.md`](./registry/REGISTRY_INDEX.md) and open **only** the matching domain file in `registry/` (or run `python scripts/search.py "<query>"` / `--hidden-gems` locally).
3. Always note whether a recommended repo comes from **Layer 1 (Curated)** or **Layer 2 (Auto-Discovered)** — and remind users that auto-discovered **Hidden Gems (<100⭐)** require extra scrutiny and a pre-install scan with **`NVIDIA/SkillSpector`**.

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

## Step 3: Mandatory Live Security Scan & Privilege Check

Never treat a catalog listing or static risk tier as proof that a third-party repository is currently safe — upstream commits can introduce prompt injections or malware at any time.

For **every** recommended repository (whether 1 match or multiple matches), do **both**:

### 3A. Live Verification via NVIDIA SkillSpector (Preferred)
1. Check if `skillspector` ([NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector)) is installed in the user's shell (`command -v skillspector` or `Get-Command skillspector`).
2. **If `skillspector` IS installed:** Run a live scan on the recommended GitHub repository **right now** before telling the user to install it:
   ```bash
   skillspector scan https://github.com/<owner>/<repo> --no-llm --format markdown
   ```
   *(Or run `python scripts/verify_skill.py https://github.com/<owner>/<repo>`.)*
   Report the **actual SkillSpector verdict and any findings** (prompt injection, data exfiltration, MCP tool poisoning, OSV.dev supply-chain CVEs) directly to the user.
3. **If `skillspector` is NOT installed:**
   - Clearly label the security section as **"Privilege Surface Only — Not Live-Scanned Yet"** (never claim a repo is verified safe without scanning).
   - Provide the exact 2-line command so the user (or you, with their permission) can run a live scan immediately:
     ```bash
     uv tool install git+https://github.com/NVIDIA/skillspector.git
     skillspector scan https://github.com/<owner>/<repo> --no-llm
     ```

### 3B. Privilege & Security Surface Tier
Always state the tool's **Security Surface** (what permissions it needs if installed):

| Risk Tier | Meaning | Typical Examples |
| :--- | :--- | :--- |
| **Low** | Pure Markdown prompts, rules, or static references; no code execution or credentials required. | `Awesome DESIGN.md`, `Stop-Slop`, `Humanizer`, `Anthropic Official Skills` |
| **Medium** | Local CLI/library, file-system access, local indexing, or controlled MCP server without broad OS/session privileges. | `Archify`, `Context Mode`, `Context7`, `Obsidian Skills`, `yt-dlp`, `Ghidra` |
| **High** | Executes arbitrary shell/code, reuses logged-in browser sessions, performs live network/pentest actions, or controls host devices. | `OpenCLI`, `Browser-Use`, `ARTEX`, `REA`, `Orca`, `T3 Code`, `scrcpy` |

- **For Medium/High-risk tools or `<100⭐` Hidden Gems:** Also recommend isolating execution inside **[NVIDIA OpenShell](https://github.com/ai-openshell/openshell)** (kernel-level Landlock/seccomp sandbox) or **[NVIDIA NemoClaw](https://github.com/NVIDIA/NemoClaw)**, and adding **[NVIDIA NeMo Guardrails](https://github.com/NVIDIA/NeMo-Guardrails)** for prompt/tool-call policy enforcement.

---

## Step 4: Standard Response Structure

Format your reply to the user with these sections:
1. **Top Recommendation** (with GitHub link & why it fits)
2. **Alternatives & Comparison** *(if 2+ tools match; otherwise note it is the only catalog match)*
3. **Security & Risk Verdict** (risk tier, required permissions, and pre-install verification tip via `NVIDIA/SkillSpector` / sandboxing via `NVIDIA/OpenShell` when applicable)
4. **Next Step** (install command or how to pair it with complementary tools)
