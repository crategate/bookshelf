---
name: glm-5.4
description: Z.ai GLM-5.4. 1M context, thinking always on, strong on long
  reasoning chains, documented to fall into long thinking loops
metadata:
  type: reference
  verified: 2026-12-11
  source: https://docs.z.ai/guides/llm/glm-5.4
---

# GLM-5.4

## Specs

- Context window 1M tokens. Max output 128K tokens.
- `thinking.type` accepts only `enabled`.
- `reasoning_effort: max` is the recommended setting.
- Recommended sampling is `thinking.clear_thinking: false`, `temperature: 1`, `top_p: 0.95`.
- For streaming, enable both `stream: true` and `tool_stream: true`.
- Images go in as `type: image_url` content blocks.

## What the vendor claims

- First flagship on the Loop Transformer architecture. 28 weight-shared layers run twice, so it reaches levels comparable to 2T to 3T parameter models without added parameters.
- Largest benchmark gains in math, scientific reasoning, and long-context tasks.
- Some of the reasoning moves from visible tokens into the loop depth, which cuts output length 10 to 14 percent on benchmarks like GPQA-Diamond and MMLU-Pro.
- Generalized coding such as games, 3D modeling, and CAD through code.
- Speed up to 200 tokens per second off-peak and 70 to 80 at peak.

## Known weakness

It can fall into overly long "marathon thinking" loops. The page says this tends to improve accuracy. For a harness that means every unit needs a turn cap and a token cap.

## Use for

Long-chain reasoning. Large-scale software engineering, cybersecurity, and coding-adjacent creative tasks.
