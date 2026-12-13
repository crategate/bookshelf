---
name: memory-benchmarks
description: What the memory vendors claim on the record, side by side, and why the numbers do not compare. Use before choosing a memory layer on a benchmark.
metadata:
  type: reference
  verified: 2026-12-12
  source: https://www.letta.com/blog/benchmarking-ai-agent-memory and https://arxiv.org/abs/2504.19413 and https://arxiv.org/abs/2501.13956
---

# Memory Benchmarks

Three sources, three benchmarks, and no two numbers that line up. Each was read from its source on 2026-12-12.

## Letta, an agent with a filesystem

2025-08-12. Letta put the LoCoMo conversation history in a file and gave one agent ordinary filesystem tools.

> This simple agent achieves 74.0% on LoCoMo with GPT-4o mini and minimal prompt tuning

They set that against Mem0's reported 68.5% for its graph variant. The post gives no latency or token figures, and it names its own conclusion. "Current memory benchmarks may not be very meaningful." Its case is that an agent capable with familiar tools matters more than a special retrieval mechanism.

## Mem0

The paper reports, against six baseline categories on LoCoMo.

| Claim | Number |
| --- | --- |
| Relative gain on the LLM as a judge metric, over OpenAI's memory | 26% |
| Graph variant over the base configuration | About 2% |
| p95 latency against full context | 91% lower |
| Token cost against full context | More than 90% lower |

## Zep

The paper reports, on Deep Memory Retrieval and LongMemEval.

| Claim | Number |
| --- | --- |
| Deep Memory Retrieval, Zep against MemGPT | 94.8% against 93.4% |
| LongMemEval accuracy | Up to 18.5% better |
| Latency | 90% lower |

## Why none of it decides anything here

- Different benchmarks. LoCoMo, Deep Memory Retrieval, and LongMemEval do not measure one thing.
- Different baselines. Each vendor ran the others' systems itself, or quoted them.
- Each sells the system it measured.
- The one independent result in the set says the benchmarks themselves may not mean much.

## What this shelf takes from it

No memory layer, no embeddings, and no graph. A filesystem an agent already knows how to search, with maps written for the reader. If a benchmark is ever wanted, it will be the Shop's own ledger, which costs nothing to keep. [shelf: sweaty-shop/ratchet/routing-log]
