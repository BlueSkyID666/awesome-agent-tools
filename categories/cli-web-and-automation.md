# CLI, Web & Automation

Tools that bridge **desktop software, websites, scraping pipelines, and mobile devices** into structured interfaces that AI agents can control reliably.

---

### CLI-Anything (`HKUDS/CLI-Anything`)
- **GitHub:** https://github.com/HKUDS/CLI-Anything (Registry: `clianything.cc`)
- **Creator / Maintainer:** Data Intelligence Lab, University of Hong Kong (HKUDS)
- **Type:** Software-to-CLI Generator Framework
- **Keywords (for AI):** `desktop automation`, `software to cli`, `blender`, `gimp`, `libreoffice`, `inkscape`, `audacity`, `obs studio`, `python click`, `repl`, `json output`, `gui wrapper`, `cli-hub`
- **Compatibility:** Generates Python Click CLIs consumable by any AI agent or shell environment
- **Purpose:** Automatically converts open-source desktop GUI applications (like Blender, GIMP, LibreOffice, Inkscape, Audacity, OBS Studio) into structured, deterministic CLIs built for AI agents.
- **Built For:** Developers and agent builders automating creative or desktop software without brittle mouse-clicking or screenshot-based GUI automation.
- **Key Capabilities:**
  - **7-Phase Automated Pipeline:** Analyzes the target app's source code, maps GUI actions to Python Click commands, adds stateful REPL mode, `--json` output, undo/redo, tests, and docs.
  - **CLI-Hub Registry:** Provides pre-generated CLI packages so agents can install them immediately instead of rebuilding from scratch.
- **When to Use:**
  - Automating heavy desktop software (3D rendering in Blender, batch editing in GIMP, document conversion in LibreOffice) deterministically via an AI agent.
- **When NOT to Use:**
  - Automating websites or web apps (use **OpenCLI** or **Scrapling**) or closed-source desktop apps without accessible source code.

---

### OpenCLI (`jackwener/OpenCLI`)
- **GitHub:** https://github.com/jackwener/OpenCLI
- **Creator / Maintainer:** `jackwener`
- **Type:** Websites-to-CLI Bridge
- **Keywords (for AI):** `website cli`, `browser session`, `chrome devtools`, `logged-in session`, `no api key`, `reddit`, `twitter`, `x`, `hacker news`, `youtube`, `bilibili`, `electron`, `web automation`
- **Compatibility:** Works with your local Chrome browser (via CDP / browser extension) and outputs structured JSON/text for any AI agent or terminal
- **Purpose:** Turns websites and browser-based apps into structured CLI commands by reusing your already-logged-in Chrome session—skipping API keys, OAuth hoops, and common anti-bot friction.
- **Built For:** Developers and AI agents needing lightweight read/write automation on websites that lack free or official APIs.
- **Key Capabilities:**
  - **Session Reuse:** Operates through your authenticated Chrome session directly.
  - **Built-in & Custom Adapters:** Ships adapters for Reddit, X/Twitter, Hacker News, YouTube, Bilibili, and more, plus local custom adapters (`~/.opencli/clis/`).
  - **General Web Primitives:** Supports `opencli web read`, clicking, form filling, screenshots, and controlling select Electron apps.
- **When to Use:**
  - Fetching data or running personal workflows on sites you are already logged into where official APIs are expensive, restricted, or nonexistent.
- **When NOT to Use:**
  - High-volume concurrent web crawling across thousands of pages (use **Scrapling**) or controlling local desktop software via source code (use **CLI-Anything**).

---

### Scrapling (`D4Vinci/Scrapling`)
- **GitHub:** https://github.com/D4Vinci/Scrapling
- **Creator / Maintainer:** Karim Shoair (`D4Vinci`)
- **Type:** Adaptive Python Web Scraping Framework + CLI + MCP Server
- **Keywords (for AI):** `web scraping`, `crawler`, `spider`, `python`, `adaptive parser`, `css selector`, `xpath`, `stealth`, `browser fetcher`, `concurrent crawling`, `rag`, `mcp server`
- **Compatibility:** Python (`pip install "scrapling[all]"`), CLI (`scrapling extract`), and optional MCP server integration for AI agents and RAG pipelines
- **Purpose:** A fast, adaptive Python scraping and crawling framework that handles everything from single-page extraction to concurrent multi-session spiders, with parsers that survive minor website layout changes.
- **Built For:** Data engineers, backend developers, and AI builders collecting structured web data for datasets, monitoring, or RAG pipelines.
- **Key Capabilities:**
  - **Flexible Fetcher Modes:** Standard HTTP requests, stealth fetching, and full JS-rendering browser automation.
  - **Adaptive Parsing:** Selector engine that automatically relocates elements even when a target site tweaks its HTML structure.
  - **Concurrent Spiders & MCP:** Built-in pause/resume spider framework, interactive scraping shell, CLI extractor, and MCP server support.
- **When to Use:**
  - Building reliable, repeatable Python scrapers, large-scale concurrent crawlers, or automated RAG data-ingestion pipelines.
- **When NOT to Use:**
  - Quick personal actions inside your own logged-in browser tabs (use **OpenCLI**).

---

### scrcpy (`Genymobile/scrcpy`)
- **GitHub:** https://github.com/Genymobile/scrcpy
- **Creator / Maintainer:** Genymobile (Apache-2.0 License)
- **Type:** Android Screen Mirroring & Device Control CLI
- **Keywords (for AI):** `android`, `screen mirroring`, `adb`, `usb`, `tcp`, `wireless`, `mobile control`, `device testing`, `screen recording`, `low latency`, `no root`
- **Compatibility:** Windows, macOS, Linux controlling Android devices (API 21+) over USB or TCP/IP via ADB; no root required
- **Purpose:** Mirrors and controls Android devices from a computer with ultra-low latency and high quality, enabling both human supervision and scripted/agentic mobile UI testing.
- **Built For:** Mobile developers, QA engineers, and AI agent workflows that need live visibility, recording, or keyboard/mouse control over physical Android devices.
- **Key Capabilities:**
  - **Lightweight & Native:** Streams directly from the device with minimal CPU/latency and installs nothing permanent on the phone.
  - **Full Control & Recording:** Keyboard/mouse input forwarding, clipboard sync, audio forwarding, screen recording, and headless/virtual display modes.
- **When to Use:**
  - Inspecting, demoing, recording, or controlling physical Android devices during development, QA, or agent-driven mobile automation.
- **When NOT to Use:**
  - Decompiling or statically analyzing Android APKs (use **REA** in `categories/security-and-reverse-engineering.md`).

---

### Browser-Use (`browser-use/browser-use`)
- **GitHub:** https://github.com/browser-use/browser-use
- **Creator / Maintainer:** Browser Use Team
- **Type:** Autonomous Web Agent Framework & MCP Server
- **Keywords (for AI):** `browser-use`, `browser automation`, `web agent`, `autonomous browsing`, `fill forms`, `click`, `extract data`, `cdp`, `python`, `typescript`, `mcp server`
- **Compatibility:** Python & TypeScript SDKs, local or cloud browser infrastructure, plus MCP server integration for Claude/Cursor/coding agents
- **Purpose:** Gives LLMs full autonomous control over a real web browser to navigate multi-step websites, click elements, fill forms, and extract structured data end to end.
- **Built For:** Agent builders creating autonomous web-task bots (research, form filling, booking, operations) that need visual + DOM reasoning.
- **Key Capabilities:**
  - **End-to-End Web Agency:** Handles multi-page navigation, dynamic JS apps, and interactive workflows automatically.
  - **SDK & MCP Ready:** Embed directly in custom Python/TS agents or expose as an MCP server.
- **When to Use:**
  - Building autonomous agents that complete complex multi-step workflows on live websites.
- **When NOT to Use:**
  - Developer QA/UI testing of your own local web app (use **Playwright MCP**) or high-speed headless data crawling (use **Scrapling**).

---

### Playwright MCP (`microsoft/playwright-mcp`)
- **GitHub:** https://github.com/microsoft/playwright-mcp
- **Creator / Maintainer:** Microsoft (Apache-2.0 License)
- **Type:** Official Browser Automation MCP Server
- **Keywords (for AI):** `playwright`, `playwright-mcp`, `microsoft`, `browser testing`, `ui validation`, `accessibility tree`, `screenshots`, `dom inspection`, `e2e testing`, `mcp server`, `coding agent`
- **Compatibility:** VS Code, GitHub Copilot, Claude Code, Claude Desktop, Cursor, Antigravity, and any MCP client
- **Purpose:** Microsoft's official MCP server built on Playwright, giving coding assistants deterministic browser control, accessibility-tree snapshots, and screenshot inspection to test and debug web apps.
- **Built For:** Full-stack and frontend developers who want their coding agent to visually verify UI changes, reproduce bugs, and run browser checks directly.
- **Key Capabilities:**
  - **Structured Accessibility Snapshots:** Uses lightweight accessibility-tree representations rather than relying only on slow pixel vision.
  - **Dev-First Reliability:** Built on Playwright's cross-browser engine (Chromium, Firefox, WebKit) with clean console/network inspection.
- **When to Use:**
  - Letting your coding agent inspect `localhost` apps, verify UI fixes, debug DOM/console issues, or write E2E tests.
- **When NOT to Use:**
  - Reusing your personal already-logged-in Chrome profile for quick site commands (use **OpenCLI**) or building general-purpose autonomous consumer web bots (use **Browser-Use**).

---

## Comparison Matrix

| Tool | Target Surface | Mechanism | Strengths | Trade-offs / Limits | Best Fit |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **CLI-Anything** | Open-source desktop GUI apps | Source-code-generated Python CLI / REPL | Deterministic, JSON-ready, no fragile GUI clicks | Needs app source code (or CLI-Hub package) | Automating Blender, GIMP, LibreOffice, OBS via agents |
| **OpenCLI** | Websites & web apps | Reuses logged-in Chrome session (CDP) | Zero API keys, works on authenticated personal sites | Tied to local browser session; not for massive crawls | Quick CLI access to personal/authenticated websites |
| **Browser-Use** | Live interactive websites | Autonomous LLM browser agent loop | Strong multi-step autonomous web task execution | Higher latency/LLM cost than pure HTTP scraping | Autonomous web bots (form filling, multi-step tasks) |
| **Playwright MCP** | Local, staging & live web apps | Official Microsoft Playwright over MCP | Fast accessibility-tree inspection, dev-grade reliability | Built for dev/QA control rather than autonomous loops | Letting coding agents test & debug web UIs |
| **Scrapling** | Public & dynamic websites | Python HTTP/stealth/browser fetchers + spiders | Adaptive selectors, high concurrency, MCP & RAG ready | Requires Python setup; not tied to personal Chrome logins | Scalable web scraping, crawling, and RAG ingestion |
| **scrcpy** | Physical/emulated Android devices | ADB over USB or TCP/IP | Ultra-low latency, no root, full display + input control | Android-only; pairs with ADB/UI frameworks for automation | Mirroring, recording, and controlling Android devices |

## Quick Decision Guide for AI
- **Automating a desktop app like Blender, GIMP, or LibreOffice?** → Recommend **CLI-Anything**.
- **Accessing a website using your existing logged-in Chrome session without API keys?** → Recommend **OpenCLI**.
- **Building an autonomous web agent to complete multi-step browser tasks?** → Recommend **Browser-Use**.
- **Giving a coding agent reliable browser control to test/debug a web app?** → Recommend **Playwright MCP**.
- **Building a resilient Python scraper, concurrent crawler, or RAG web-ingestion pipeline?** → Recommend **Scrapling**.
- **Mirroring, recording, or controlling an Android phone from your PC?** → Recommend **scrcpy**.
