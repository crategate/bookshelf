---
name: zai-coding-plan
description: Z.ai GLM Coding Plan endpoints, the credit formula, tier quotas,
  per-model multipliers, and the off-peak discount
metadata:
  type: reference
  verified: 2026-12-11
  source: https://docs.z.ai/devpack/overview and https://docs.z.ai/devpack/quick-start
---

# Z.ai GLM Coding Plan

## Endpoints

| Protocol | Base URL |
| --- | --- |
| Anthropic Messages | `https://api.z.ai/api/anthropic` |
| OpenAI Chat Completions | `https://api.z.ai/api/coding/paas/v4` |
| OpenAI Responses | `https://api.z.ai/api/v1` |

Keys for the individual plan, the team plan, and the standard API are not interchangeable.

## Model IDs

Only three can be called on the plan. `GLM-5.4`, `GLM-5.3`, `GLM-5.3-Flash`.

## Metering

Usage is metered in credits.

```
credits = (input_tokens * input_mult
         + cached_input_tokens * cached_mult
         + output_tokens * output_mult) / 10,000
```

| Plan | Credits per 5 hours | Weekly credits |
| --- | --- | --- |
| Lite | 2,000 | 10,000 |
| Pro | 12,000 | 60,000 |
| Max | 28,000 | 140,000 |

The 5-hour credits are described as dynamically refreshed. The quota resets 5 hours after consumption, so it is a rolling window. Weekly credits reset every 7 days.

## Per-model multipliers

| Model | Input | Cached input | Output |
| --- | --- | --- | --- |
| GLM-5.4 | 4.6 | 1.1 | 16 |
| GLM-5.3 | 6.9 | 1.7 | 24 |
| GLM-5.3-Flash | 1.15 | 0.28 | 4 |

The Flash numbers are a promo at 50 percent of the original rate, from Nov 24 to Dec 24 2026. The original rate is 2.3, 0.56, and 8.

MCP servers on the plan (Web Search, Web Reader, Zread) cost 1.2 output multiplier per call. MCP usage is deducted in credits.

## Off-peak discount

Off-peak usage costs half. Peak hours are Monday to Friday, 14:00 to 18:00 Singapore time (UTC+8). Las Vegas is UTC-8 in winter, so peak lands at 10pm to 2am local.

## Things to know

- The plan docs say it is limited to supported tools. The FAQ says API calls outside supported tools are not available. A custom harness is outside the letter of that.
- The GLM-5.3 page says GLM Coding Plan subscribers can only use the OpenAI Chat Completion protocol.
- GLM-5.4 carries 1.5x the weekly quota allowance of GLM-5.3.
- The plan includes MCP servers for vision, web search, and web reading.

## Consequences for routing

GLM-5.4 is newer than GLM-5.3 and costs two thirds of its credits for the same tokens. Flash costs about a quarter of GLM-5.4 during the promo and half after.

## Worked example

60 units at about 25K input, 5K cached, and 1.5K output each on GLM-5.4.

```
per unit = (25000*4.6 + 5000*1.1 + 1500*16) / 10000 = 14.45 credits
total    = 867 credits = 7.2 percent of a Pro 5-hour window
```
