---
name: glm-5.3
description: Z.ai GLM-5.3. 1M context, text only, the plan's best published
  security benchmark numbers, 1.5x the credits of GLM-5.4
metadata:
  type: reference
  verified: 2026-12-11
  source: https://docs.z.ai/guides/llm/glm-5.3
---

# GLM-5.3

## Specs

- Context window 1M tokens. Max output 128K tokens. Text-only input.
- `thinking.type` accepts only `enabled`. Disabling reasoning is no longer supported.
- `reasoning_effort` is `low`, `high`, or `max`, described as lightweight, enhanced, and deep reasoning. Default `max`.
- For coding the page recommends `max`.

## What the vendor claims

- About 50 percent gain over GLM-5.2 on Z.ai Code Bench.
- Best open-source results on Terminal Bench 3.0 (28.3), Agents' Last Exam (28.5), and DeepSWE v1.1 (66.9).
- Token efficiency. At max effort it beats GLM-5.2 using about three quarters of the output tokens.
- Cybersecurity. Top score on CyberGym at 84.5 percent, more than double GLM-5.2 on ExploitBench at 54.4 percent.

## Stated limits

- Trails Claude Fable 5 on Z.ai Code Bench, 34.5 against 39.5.
- Behind Mythos 5 and GPT-5.6 Sol on ExploitBench.
- No vision. Reasoning cannot be turned off.
- GLM Coding Plan subscribers can only use the OpenAI Chat Completion protocol.

## Use for

Complex software engineering, terminal operations, long-horizon agent tasks, and vulnerability discovery.

## Routing note

On the coding plan it costs 1.5 times the credits of GLM-5.4 for the same tokens, so it earns a slot only where its published security numbers matter.
