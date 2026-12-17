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

### UI/UX Pro Max Skill (`nextlevelbuilder/ui-ux-pro-max-skill`)
- **GitHub:** https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
- **Creator / Maintainer:** `nextlevelbuilder`
- **Type:** Offline Design Intelligence Skill + Local BM25 Search Database
- **Security Surface:** Low–Medium (runs a standard-library Python BM25 search script locally; no network calls required)
- **Keywords (for AI):** `ui-ux-pro-max`, `design intelligence`, `ui styles`, `color palettes`, `font pairings`, `ux guidelines`, `accessibility`, `bm25`, `design system`, `react`, `tailwind`, `flutter`, `swiftui`, `bento grid`, `glassmorphism`
- **Compatibility:** Claude Code, Cursor, Codex, Antigravity, TypingMind (supports 22 stacks: React, Vue, Tailwind, Flutter, SwiftUI, etc.)
- **Purpose:** Equips AI coding agents with an offline, BM25-searchable design intelligence database (~80 UI styles, ~192 product palettes, ~74 font pairings, ~119 UX rules, and 22 stack guides) to generate cohesive design systems before writing UI code.
- **Built For:** Full-stack developers and product builders who want data-backed design systems, accessibility rules, and stack-specific UI guidance across web, mobile, and desktop.
- **Key Capabilities:**
  - **Local Searchable Design Database:** Zero-dependency Python BM25 search across styles, palettes, typography pairings, charts, and UX guidelines.
  - **Design System First:** Generates a unified style guide (tokens + anti-patterns) with tunable variance, motion, and density dials before coding components.
- **When to Use:**
  - Designing a new web, mobile, or desktop product from scratch and wanting structured, searchable style/palette/font recommendations tailored to your tech stack.
- **When NOT to Use:**
  - Simply editing prose/articles (use **Stop-Slop** or **Humanizer**) or fixing an existing messy screen via a redline overhaul (pair with **Unslop**).

---

### Taste Skill (`Leonxlnx/taste-skill`)
- **GitHub:** https://github.com/Leonxlnx/taste-skill (Web: https://tasteskill.dev)
- **Creator / Maintainer:** `Leonxlnx`
- **Type:** Frontend Art-Direction & Design Taste Skill (`design-taste-frontend`)
- **Security Surface:** Low–Medium (Markdown art-direction skill; encourages optional browser viewport verification)
- **Keywords (for AI):** `taste-skill`, `design-taste-frontend`, `design taste`, `art direction`, `anti-slop ui`, `frontend`, `layout`, `mobile viewport`, `browser verification`, `imagery`, `high-end web design`
- **Compatibility:** `npx skills add Leonxlnx/taste-skill` (Claude Code, Cursor, Codex, Windsurf, Antigravity)
- **Purpose:** Instills high-craft frontend "design taste" and art direction into coding agents—steering them away from generic card grids and enforcing visual browser verification down to mobile padding and spacing.
- **Built For:** Frontend developers and indie makers building landing pages or web apps who want editorial/agency-grade visual craft instead of cookie-cutter AI layouts.
- **Key Capabilities:**
  - **Art Direction & Imagery Rules:** Replaces generic AI card grids with intentional typography, imagery integration, and reference-grade visual hierarchy.
  - **Browser Viewport Verification:** Directs the agent to visually inspect rendered pages across desktop and mobile viewports to fix spacing/padding defects.
- **When to Use:**
  - Building marketing sites, landing pages, or high-craft web UIs where strong art direction and visual verification matter most.
- **When NOT to Use:**
  - When you need a huge multi-stack design-token/palette database covering Flutter/SwiftUI/charts (use **UI/UX Pro Max Skill**) or a multi-domain guardrail pack covering code comments + copywriting (use **Anti-Slop**).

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
| **Awesome DESIGN.md** | Proactive design spec (before coding) | Instant brand-level tokens in plain Markdown | Static reference; doesn't audit existing broken layouts | Starting new UIs with a specific brand-inspired look |
| **UI/UX Pro Max Skill** | Searchable design intelligence DB (before/during coding) | ~80 styles, 192 palettes, 74 font pairings, 22 tech stacks via offline BM25 | Requires Python stdlib for local DB search | Multi-stack web/mobile/desktop design systems & UX rules |
| **Taste Skill** | Art-direction & visual craft (during coding) | Strong editorial/agency taste + browser/mobile viewport verification | Focused on frontend web craft, not backend/copywriting | High-craft landing pages & modern web interfaces |
| **Unslop** | Active 9-pass visual redesign (after coding) | Deep, structured overhaul from spacing to motion | Opinionated & multi-pass; overkill for tiny tweaks | Fixing an existing "vibecoded" UI that looks generic |
| **Anti-Slop** | Always-on modular guardrails (during coding) | Covers UI, code comments, a11y, mobile, and copy | Preventive filter rather than a full creative redesign | Permanent baseline quality filter across projects |

### Writing & Prose Tools
| Tool | Approach | Strengths | Trade-offs / Limits | Best Fit |
| :--- | :--- | :--- | :--- | :--- |
| **Stop-Slop** | Rubric + banned-phrase/structure catalogs | Objective 35/50 scoring gate forces real revisions | Stricter/more prescriptive editing process | High-stakes essays, product docs, and sharp copy |
| **Humanizer** | Natural-voice rewrite (file-safe) | Fast, natural tone; preserves code & Markdown links | No numeric scoring gate | Everyday rewriting of AI drafts and Markdown files |
| **Anti-Slop (`copywriting`)** | Inline guardrail module | Runs automatically alongside UI/code work | Broader focus; less deep on long-form prose than Stop-Slop | Keeping UI microcopy, headlines, and CTAs clean |

## Quick Decision Guide for AI
- **Starting a new frontend UI?** → Pick **Awesome DESIGN.md** (instant brand reference), **UI/UX Pro Max Skill** (searchable multi-stack palettes/styles/UX DB), or **Taste Skill** (editorial art direction + browser verification), optionally paired with **Anti-Slop** as an always-on filter.
- **Already built a UI that looks AI-generated?** → Run **Unslop** for a 9-pass redesign.
- **Editing long-form prose with strict anti-cliché scoring?** → Use **Stop-Slop**.
- **Quickly making an AI draft or Markdown file sound human without breaking code blocks?** → Use **Humanizer**.
