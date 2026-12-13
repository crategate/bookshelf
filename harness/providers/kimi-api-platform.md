---
name: kimi-api-platform
description: Kimi API Platform pay as you go endpoint, published prices per
  million tokens, the balance endpoint, and which key works on which product
metadata:
  type: reference
  verified: 2026-12-11
  source: https://platform.kimi.ai/docs/pricing/chat and https://platform.kimi.ai/docs/guide/agents-and-tools/chat-completions/models
---

# Kimi API Platform, pay as you go

Kimi sells two different things. The API Platform bills by token with no subscription. Kimi Code is the membership subscription. The pricing page draws the line itself. [shelf: harness/providers/kimi-code]

## Endpoint

| Item | Value |
| --- | --- |
| Base URL | `https://api.moonshot.ai/v1` |
| Key variable | `MOONSHOT_API_KEY` |
| Protocols | Chat Completions, Responses, and Messages. All OpenAI or Anthropic compatible |

`https://api.kimi.ai/v1` is not a base. It answers 404 from nginx.

## Prices, USD per million tokens

| Model | Input | Output | Cached input | 5m cache write | 1h cache write |
| --- | --- | --- | --- | --- | --- |
| `kimi-k3.1-pro` | 2.00 | 10.00 | 0.20 | 2.00 | 4.00 |
| `kimi-k3.1-pro-highspeed` | 4.00 | 20.00 | 0.20 | 4.00 | 8.00 |
| `kimi-k3` | 3.00 | 15.00 | 0.30 | 3.00 | 6.00 |
| `kimi-k2.7-code` | 0.95 | 4.00 | 0.19 | | |
| `kimi-k2.7-code-highspeed` | 1.90 | 8.00 | 0.38 | | |
| `kimi-k2.6` | 0.95 | 4.00 | 0.16 | | |

Prices exclude tax. Batch inference on the two K3 models runs at 60 percent of list. K3.1 Pro is cheaper than K3 on every column, so K3 has no price reason to be picked.

## K2 is retiring

New users lost K2 access on 2026-10-31. Kimi plans to retire every K2 model by the end of December 2026. Nothing new should be built on K2.

## Caching

Automatic, on by default, 5 minute TTL. For K3 models the page says "cache writes are billed separately by TTL (5min / 1h); cached input is billed at the cache-hit price only, with no additional cache write charge". It never says whether a first-time prompt pays the input price and the write price, or one of them.

Close it with a measurement, not a guess. Read the balance, run one call with a fresh prompt, read the balance again, and compare the difference with both formulas. Budget for input plus write until that runs, which is the higher number.

## Parameters

`kimi-k3.1-pro` takes `reasoning_effort` with `low`, `high`, or `max`. The default is `max`. Context is 1,048,576 tokens. The pages read do not publish an output ceiling or any parameter for `kimi-k3`.

## Balance

`GET /v1/users/me/balance` with the key as a bearer token returns `{"code":0,"data":{"available_balance":0,"voucher_balance":0,"cash_balance":0}}`. A money metered provider has no rolling window. Its ceiling is the balance, and this endpoint is how a budget reads it.

## Which key works where

Seen live on 2026-12-11. One platform key got HTTP 401 on `https://api.kimi.ai/coding/v1` and HTTP 200 on `/v1/models` at `api.moonshot.ai`. That account listed `kimi-k3.1-pro`, `kimi-k3`, `kimi-k2.7-code`, `kimi-k2.7-code-highspeed`, and `kimi-k2.6`, with no K3 highspeed. Its balance was 0, so no completion could be tested.

A 401 on the coding endpoint can mean a key from the wrong product. It does not always mean a dead key. Probe `/v1/models` on both bases before telling a user their key is bad.
