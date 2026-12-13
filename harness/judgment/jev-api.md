---
name: jev-api
description: The Jev judgment API from TypeSafe. One state, many atomic
  questions, structured answers. Endpoint, primitives, and calling rules
metadata:
  type: reference
  verified: 2026-12-11
  source: https://docs.typesafe.ai and the local jev_mcp.py setup
---

# Jev

A "System One" model from TypeSafe. It does not generate text. It evaluates typed questions against a state and returns structured results.

## API

- Endpoint `https://api.typesafe.ai/v1/systemone`.
- Request body is `{model, state, questions}`. Model is `jev-latest`, which answered as `jev-1.13` on 2026-10-15.
- State can be text, JSON, or images.
- The key is a TypeSafe API key. Pricing and rate limits were not verified.

## Primitives

| Type | Asks | Returns |
| --- | --- | --- |
| Choice | Choose one option from a list | `choice`, `probabilities`, `confidence` |
| Score | Score the state on a rubric | `score`, `probabilities`, `confidence` |
| Noul | Is this statement true | `noul`, 0 to 1 |
| Box | Where is it in this image | `box` with edges, `confidence` |

Any mix goes in one request. Each question is evaluated in parallel and in isolation against the same state, and adding questions barely changes response time.

## Calling rules

- One well-scoped thing per question, something a person could gut-check in seconds.
- Decompose a multi-factor judgment into separate questions and combine the results in code.
- Confidence near 0.5 is a coin flip. Surface the trade-off instead of acting.
- Treat answers as strong hints. On anything touching security or money, verify with a real read.
- Never send secrets in the state. Screen every state before it leaves the machine.

## Where it sits

A Jev call is still a model call. It is cheaper and more consistent than a full generation turn, but it is not a rule. Log every call so stable judgments can be replaced by deterministic rules over time.

## Existing setup

The boss already runs Jev in zcode, Kimi, and Codewhale through a Python stdio script per tool that wraps this HTTP API. See `kev/machine-and-tools/jev-mcp-zcode-setup.md`. An open-source server, `jkudish/jev-mcp`, exposes twelve tools including a diff review and gate flow.
