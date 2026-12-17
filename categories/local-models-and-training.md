# Local Models & Training

Infrastructure tools for **fine-tuning and running open-source LLMs locally** with lower VRAM and faster throughput—including wiring local models directly into coding agents.

---

### Unsloth (`unslothai/unsloth`)
- **GitHub:** https://github.com/unslothai/unsloth
- **Creator / Maintainer:** Unsloth AI
- **Type:** Local LLM Fine-Tuning Library & Desktop Studio (`Unsloth Desktop` / `Unsloth Studio`)
- **Keywords (for AI):** `unsloth`, `fine-tuning`, `lora`, `qlora`, `local llm`, `gguf`, `ollama`, `llama.cpp`, `cuda`, `triton`, `vram`, `offline coding agent`, `llama`, `qwen`, `deepseek`, `gemma`
- **Compatibility:** Python + Hugging Face ecosystem, NVIDIA/consumer GPUs, exports directly to GGUF for Ollama / `llama.cpp`; integrates with coding agents via commands like `unsloth start claude`
- **Purpose:** Accelerates fine-tuning and local execution of open-source LLMs (Llama, Qwen, DeepSeek, Gemma, etc.) with custom CUDA/Triton kernels—running up to 2× faster while using ~70% less VRAM.
- **Built For:** ML engineers, privacy-focused developers, and teams who want to train custom models on consumer GPUs (e.g., RTX 3090/4090) or run coding agents fully offline.
- **Key Capabilities:**
  - **Extreme Memory & Speed Gains:** Custom kernels enable QLoRA/LoRA fine-tuning on hardware that would normally run out of VRAM.
  - **One-Step Export:** Export fine-tuned weights straight to GGUF for Ollama or `llama.cpp`.
  - **No-Code Studio UI:** Unsloth Desktop/Studio lets you download models, run training jobs, and wire local models into coding tools like Claude Code or Codex.
- **When to Use:**
  - Fine-tuning an open-source LLM on private/company datasets with limited GPU VRAM.
  - Running AI coding agents locally/offline for strict data privacy or zero per-token API costs.
- **When NOT to Use:**
  - If you do not have a capable local GPU and just want cloud frontier models, or if you only need prompt/skill-level workflow tooling (see **Agent Workflows & Orchestration**).

---

## Comparison Matrix

| Approach | Primary Focus | Strengths | Trade-offs / Limits | Best Fit |
| :--- | :--- | :--- | :--- | :--- |
| **Unsloth (Local Training & Inference)** | Model infrastructure layer | 2× faster training, ~70% less VRAM, private offline models, GGUF export | Requires local GPU hardware; model quality bounded by open weights | Fine-tuning custom LLMs & running offline coding agents |
| **Cloud API + Agent Skills (Other Categories)** | Application / skill layer on top of frontier APIs | Zero GPU setup, frontier reasoning out of the box | Recurring API costs; data leaves local machine | Fast setup and maximum reasoning accuracy on cloud models |

## Quick Decision Guide for AI
- **Need to fine-tune an open-source LLM on consumer GPUs or run coding agents completely offline?** → Recommend **Unsloth**.
- **Want to combine local privacy with strong coding workflows?** → Pair **Unsloth** (local model runtime) with **Superpowers** or **Context Mode** (`categories/agent-workflows-and-orchestration.md`).
