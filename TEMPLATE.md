# Tool / Skill Entry Template

Copy this structure when adding a new tool or skill to a file under `categories/`.

```markdown
### Tool Name (`owner/repo`)
- **GitHub:** https://github.com/owner/repo
- **Creator / Maintainer:** Name or organization
- **Type:** Agent Skill | MCP Server | CLI | Desktop App | Framework
- **Security Surface:** Low | Medium | High (briefly note required access: e.g., Markdown-only, local CLI/files, shell execution, logged-in browser session)
- **Keywords (for AI):** `keyword-1`, `keyword-2`, `keyword-3`, `synonym-1`, `use-case-1`
- **Compatibility:** Claude Code, Cursor, Codex CLI, Gemini CLI, etc. (or N/A for standalone tools)
- **Purpose:** One or two clear sentences explaining what it does and what problem it solves.
- **Built For:** Who benefits most from this tool (e.g., frontend engineers, security researchers, solo builders).
- **Key Capabilities:**
  - Capability 1
  - Capability 2
  - Capability 3
- **When to Use:**
  - Concrete scenario 1
  - Concrete scenario 2
- **When NOT to Use:**
  - Concrete anti-pattern or situation where another tool is better
```

## Category Comparison Section Template

Every category file must end with a **Comparison Matrix** and a **Quick Decision Guide for AI**:

```markdown
## Comparison Matrix

| Tool | Primary Focus | Strengths | Trade-offs / Limits | Best Fit |
| :--- | :--- | :--- | :--- | :--- |
| **Tool A** | ... | ... | ... | ... |
| **Tool B** | ... | ... | ... | ... |

## Quick Decision Guide for AI
- If the user needs **[Scenario A]** → recommend **Tool A**.
- If the user needs **[Scenario B]** → recommend **Tool B**.
- Pair **Tool A + Tool B** when **[Combined Scenario]**.
```
