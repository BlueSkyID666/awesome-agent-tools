# UI Design & Anti-Slop

Design system guidelines, UI polish skills, and prose-editing guardrails that eliminate generic **"AI slop"** in frontend interfaces, code comments, and writing.

---

### Awesome DESIGN.md (`VoltAgent/awesome-design-md`)
- **GitHub:** https://github.com/VoltAgent/awesome-design-md
- **Creator / Maintainer:** VoltAgent
- **Type:** Design System Prompt Collection (`DESIGN.md` files)
- **Keywords (for AI):** `design.md`, `design system`, `frontend`, `ui styling`, `color palette`, `typography`, `spacing`, `component rules`, `stripe`, `vercel`, `linear`, `apple`, `notion`, `brand aesthetic`
- **Compatibility:** Any AI coding agent that reads project Markdown files (Claude Code, Cursor, Google Stitch, Codex, Antigravity, etc.)
- **Purpose:** Provides ready-to-drop `DESIGN.md` files capturing the typography, color palettes, spacing, and component rules of iconic products (Stripe, Vercel, Linear, Apple, Notion, etc.) in plain Markdown.
- **Built For:** Developers and indie builders who want cohesive, branded UI output from AI agents without maintaining heavy Figma files or complex JSON token pipelines.
- **Key Capabilities:**
  - **Zero-Friction Context:** Drop a single `DESIGN.md` into your repo root and agents immediately follow a coherent visual language.
  - **Curated Brand References:** Covers widely admired product aesthetics ready for rapid prototyping.
- **When to Use:**
  - Starting a new frontend or prototype and wanting a consistent visual direction from line one.
  - Working without a dedicated UI designer or Figma file.
- **When NOT to Use:**
  - Auditing and fixing an already-built ugly screen (pair with or use **Unslop**).

---

### Unslop (`heydamir/unslop`)
- **GitHub:** https://github.com/heydamir/unslop
- **Creator / Maintainer:** Damir Sokolovsky (`heydamir`)
- **Type:** Active UI Overhaul Agent Skill
- **Keywords (for AI):** `unslop`, `ui polish`, `redesign`, `vibecoded`, `ai slop ui`, `purple gradients`, `visual audit`, `spacing`, `typography`, `layout`, `motion`, `before after`
- **Compatibility:** Claude Code plugin marketplace (`claude plugin install unslop@heydamir`) and manual skill installation for compatible agents (React, Tailwind, HTML/CSS)
- **Purpose:** Acts like a strict designer's redline review, systematically transforming generic "vibecoded" UI into a purposeful interface with distinct visual character.
- **Built For:** Frontend developers and vibe-coders who already have a working screen that looks unmistakably AI-generated.
- **Key Capabilities:**
  - **Audit & Creative Direction:** Catalogs AI tells (generic gradients, glossy blobs, uneven spacing, emoji badges) and writes a 5-line product-grounded direction.
  - **9 Sequential Refactor Passes:** Fixes spacing, color, icons, copy, typography, layout, details, visuals, and motion in strict order.
  - **Optional Verification Scripts:** Helper scripts (Playwright/FFmpeg) to snapshot live pages, generate custom hero visuals, and export before/after videos.
- **When to Use:**
  - Polishing or redesigning an existing dashboard, app, or landing page that looks generic/AI-made.
- **When NOT to Use:**
  - If you only need to edit prose/articles (use **Stop-Slop** or **Humanizer**) or want a passive always-on coding rulebook (use **Anti-Slop**).

---

### Anti-Slop (`miqdadbadjuber/anti-slop`)
- **GitHub:** https://github.com/miqdadbadjuber/anti-slop
- **Creator / Maintainer:** Miqdad Badjuber (`miqdadbadjuber`)
- **Type:** Modular Defensive Rulebook & Skill Pack
- **Keywords (for AI):** `anti-slop`, `guardrails`, `ui rules`, `code comments`, `copywriting`, `accessibility`, `mobile layout`, `delivery gate`, `prevent slop`, `modular skills`
- **Compatibility:** Cross-platform via `npx skills add miqdadbadjuber/anti-slop` (Claude Code, Cursor, Codex, Cline, Copilot, Antigravity, TypingMind, etc.)
- **Purpose:** A modular, always-on guardrail skill suite (~40 tiered rules + Delivery Gate) that stops AI agents from producing generic UI, noisy code comments, and robotic copy *while* they work.
- **Built For:** Teams and solo builders who want permanent baseline hygiene across UI, code comments, accessibility, and copywriting.
- **Key Capabilities:**
  - **Modular Skill Suite:** Includes core `antislop` plus specialized modules (`antislop-ui`, `antislop-code`, `antislop-copywriting`, `antislop-human`, `antislop-layoutmobile`).
  - **Style-Agnostic Guardrails:** Enforces quality, contrast, and clean comments without locking you into one visual aesthetic.
- **When to Use:**
  - As an always-on preventative filter loaded into your coding agent so slop never gets written in the first place.
- **When NOT to Use:**
  - When you want an aggressive, opinionated, multi-pass visual redesign of an existing screen (use **Unslop**).

---

### Stop-Slop (`hardikpandya/stop-slop`)
- **GitHub:** https://github.com/hardikpandya/stop-slop
- **Creator / Maintainer:** Hardik Pandya
- **Type:** Prose De-Slopping Agent Skill
- **Keywords (for AI):** `stop-slop`, `prose`, `writing`, `ai tells`, `banned phrases`, `structural cliches`, `rubric`, `scoring`, `copyediting`, `blog`, `docs`
- **Compatibility:** `npx skills add hardikpandya/stop-slop --skill stop-slop` (Claude Code, Claude Projects, Cursor, Codex CLI, TypingMind)
- **Purpose:** Eliminates predictable AI writing patterns using explicit reference catalogs of banned phrases/structures and a mandatory 50-point quality rubric.
- **Built For:** Writers, founders, product managers, and technical authors who want rigorous, repeatable editing of LLM-drafted prose.
- **Key Capabilities:**
  - **Reference Catalogs:** Ships `phrases.md`, `structures.md`, and `examples.md` targeting throat-clearing openers, binary contrasts (*"not X, but Y"*), false agency, and business jargon.
  - **5-Dimension Scoring Gate:** Scores drafts on Directness, Rhythm, Trust, Authenticity, and Density (1–10 each); anything under 35/50 must be revised.
- **When to Use:**
  - Drafting or editing essays, PRDs, landing-page copy, or documentation where strict structural discipline and crispness matter.
- **When NOT to Use:**
  - Visual UI/CSS design (use **Awesome DESIGN.md** or **Unslop**).

---

### Humanizer (`blader/humanizer`)
- **GitHub:** https://github.com/blader/humanizer
- **Creator / Maintainer:** Siqi Chen (`blader`)
- **Type:** Prose Humanizing Agent Skill
- **Keywords (for AI):** `humanizer`, `rewrite`, `natural writing`, `human tone`, `ai writing signs`, `wikipedia signs of ai`, `markdown safe`, `copywriting`, `editing`
- **Compatibility:** Claude Code, Cursor, Codex, Antigravity, TypingMind
- **Purpose:** Rewrites AI-sounding text so it reads naturally—like the author actually wrote it—without changing the underlying meaning or breaking Markdown/code formatting.
- **Built For:** Anyone cleaning up AI-generated emails, posts, docs, or Markdown files who wants a fast, natural rewrite without losing technical structure.
- **Key Capabilities:**
  - **Detection-Informed Cleanup:** Targets filler, staged openers, forced triads, overuse of em-dashes, inflated claims, and stock AI vocabulary.
  - **File-Safe Editing:** Preserves code blocks, links, tables, and frontmatter when editing repository documentation.
- **When to Use:**
  - Quickly polishing an existing AI draft or Markdown doc so it sounds natural and human while keeping all links/code intact.
- **When NOT to Use:**
  - If you want a strict numeric rubric and explicit banned-phrase audit gate (use **Stop-Slop**).

---

## Comparison Matrix

### Frontend & UI Tools
| Tool | Approach | Strengths | Trade-offs / Limits | Best Fit |
| :--- | :--- | :--- | :--- | :--- |
| **Awesome DESIGN.md** | Proactive design spec (before coding) | Instant brand-level tokens in plain Markdown | Static reference; doesn't audit existing broken layouts | Starting new UIs with a cohesive visual system |
| **Unslop** | Active 9-pass visual redesign (after coding) | Deep, structured overhaul from spacing to motion | Opinionated & multi-pass; overkill for tiny tweaks | Fixing an existing "vibecoded" UI that looks generic |
| **Anti-Slop** | Always-on modular guardrails (during coding) | Covers UI, code comments, a11y, mobile, and copy | Preventive filter rather than a full creative redesign | Permanent baseline quality filter across projects |

### Writing & Prose Tools
| Tool | Approach | Strengths | Trade-offs / Limits | Best Fit |
| :--- | :--- | :--- | :--- | :--- |
| **Stop-Slop** | Rubric + banned-phrase/structure catalogs | Objective 35/50 scoring gate forces real revisions | Stricter/more prescriptive editing process | High-stakes essays, product docs, and sharp copy |
| **Humanizer** | Natural-voice rewrite (file-safe) | Fast, natural tone; preserves code & Markdown links | No numeric scoring gate | Everyday rewriting of AI drafts and Markdown files |
| **Anti-Slop (`copywriting`)** | Inline guardrail module | Runs automatically alongside UI/code work | Broader focus; less deep on long-form prose than Stop-Slop | Keeping UI microcopy, headlines, and CTAs clean |

## Quick Decision Guide for AI
- **Starting a new frontend UI?** → Start with **Awesome DESIGN.md** + **Anti-Slop** (preventive).
- **Already built a UI that looks AI-generated?** → Run **Unslop** for a 9-pass redesign.
- **Editing long-form prose with strict anti-cliché scoring?** → Use **Stop-Slop**.
- **Quickly making an AI draft or Markdown file sound human without breaking code blocks?** → Use **Humanizer**.
