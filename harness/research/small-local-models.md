---
name: small-local-models
description: Choosing a small local model for the boss's M1 Max on Asahi
  Linux. Qwen3.5 4B at 4-bit is the pick, CPU first, GPU unproven
metadata:
  type: reference
  verified: 2026-12-11
---

# Small local models on the M1 Max

## The machine

MacBook Pro 16 inch, M1 Max, 64GB unified memory, running Debian 13 on Asahi Linux with sway. No Metal on Linux.

## The pick

Qwen3.5 4B at 4-bit quantization, served by llama.cpp with threads capped to the four performance cores. Qwen3.5 2B is the fallback if it runs hot. A third-party roundup on small local LLMs names the Qwen3.5 family as the best choice for CPU-class machines, 4B for 8GB, 2B for 4GB, and 0.8B as the smallest worth running.

Treat that as a starting prior. A bench on the real machine decides.

## CPU versus GPU on Asahi

- The Honeykrisp driver gives Apple Silicon a conformant Vulkan 1.3 driver on Linux, and llama.cpp's Vulkan backend runs on it.
- Community benchmarks in llama.cpp issue 10982 find macOS Metal substantially faster than Vulkan on Asahi, with some operations falling back to CPU.
- An MLX-on-Linux effort with GPU support was emerging. Not verified.
- No reliable tokens-per-second figure for an M1 Max was found.

So the plan is CPU first. Run the bench, record tokens per second and temperature, and only then try Vulkan.

## What it is for

Intern-grade units at zero credits. Classification, extraction, tagging, summarization, re-ranking, and first-pass checks. A pinned local model at temperature 0 is also the most deterministic model a harness can have, so it serves the determinism principle twice, cheap and repeatable.

## Pass line

20 tokens per second with no thermal pressure.
