---
name: glm-5.3-flash
description: Z.ai GLM-5.3-Flash. 1M context, 18B active parameters, fast,
  multimodal, about a quarter of the credits of GLM-5.4 during its promo
metadata:
  type: reference
  verified: 2026-12-11
  source: https://docs.z.ai/guides/llm/glm-5.3-flash
---

# GLM-5.3-Flash

## Specs

- Context window 1M tokens. Max output 128K tokens.
- 320B total parameters, 18B activated. Hybrid sparse and linear attention.
- `thinking.type` accepts only `enabled`. Thinking cannot be turned off.
- Recommended settings are `thinking.clear_thinking: false`, `temperature: 1`, `top_p: 0.95`, `reasoning_effort: max`.
- For streaming, enable both `stream: true` and `tool_stream: true`.
- FlashX, a faster serving tier at 200 tokens per second, is not on the GLM Coding Plan.

## What the vendor claims

- Strong intelligence at very low cost, about $0.045 per task discounted. Scores 57 on Artificial Analysis Index v4.1.1.
- Beats GLM-5.2 on coding and agentic benchmarks, DeepSWE 63.4 against 46.2.
- Attention compute cut 3x and KV cache 4.4x against GLM-5.3.
- Native multimodal. Image, video, and file input. Visual coding, GUI operation, and computer-use loops.
- Office deliverables, financial workflows, game prototypes, CAD.

## Stated limits

Overall performance sits slightly below Claude Opus 4.8. Its KV cache is still larger than Kimi-K3 and DeepSeek-V4-Flash.

## Use for

Cheap, high-volume units. Classification, extraction, summarization, small edits, first-pass review, and screenshot checks.
