---
name: kimi-code
description: Kimi Code endpoints, tier structure, how quota is counted, the
  User-Agent rule, and how reasoning effort is passed
metadata:
  type: reference
  verified: 2026-12-11
  source: https://www.kimi.com/code/docs/en/ and https://www.kimi.com/code/docs/en/kimi-code/membership.html
---

# Kimi Code

## Endpoints

| Protocol | Overseas | China |
| --- | --- | --- |
| OpenAI compatible, Chat Completions and Responses | `https://api.kimi.ai/coding/v1` | `https://api.kimi.com/coding/v1` |
| Anthropic compatible | `https://api.kimi.ai/coding/` | `https://api.kimi.com/coding/` |

The Anthropic base takes `/v1/messages`. Kimi Code is for membership subscriptions. Pay-as-you-go product integration belongs on the Kimi Platform at `https://api.moonshot.ai/v1`.

## Keys

Members create keys in the Kimi Code Console, up to five, each shown once. The Kimi CLI itself signs in with OAuth, so its config holds no API key to reuse.

## Tiers

Plans were renamed with prices unchanged.

| Item | Legacy plans | New plans |
| --- | --- | --- |
| Kimi Code access | Andante and above | Plus and above |
| K3.1 Pro and K3 access | Moderato and above | Plus and above |
| K3.1 Pro and K3 1M context | Allegretto and above | Pro and above |
| HighSpeed access | Allegretto and above | Pro and above |

## Quota

- A rolling 5-hour rate window on every plan. It recovers when the window rolls over.
- New members have no weekly limit, only a monthly total. Legacy members keep a 7-day refresh from the subscription date.
- Hitting the monthly total freezes Kimi Code until it resets.
- Quota is shared across the CLI, VS Code, the desktop app, and third-party tools. All devices and keys share it.
- Extra Usage is an optional balance that takes over when quota runs out, billed near API pricing. Their examples are about 0.03 yuan for a simple request and 1.6 yuan for a complex multi-step task.

The docs page gives no numeric quota per tier. It points to the plan page and the Kimi Code Console for real-time remaining quota.

## User-Agent

"Please maintain the tool's real identity identifier when using. Tampering with the client identifier (User-Agent) is considered a violation and may result in suspension of membership benefits."

## Reasoning effort

On the OpenAI compatible endpoints the parameter is `reasoning_effort` with `low`, `high`, or `max`. Null or missing uses the model default. An unknown value returns HTTP 400. Changing effort mid-session invalidates the context cache. On the Anthropic compatible endpoint the docs give the value mapping but do not name the parameter.
