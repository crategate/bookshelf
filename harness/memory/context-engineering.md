---
name: context-engineering
description: Anthropic on context as a finite resource. The attention budget, context rot, just in time retrieval, and notes outside the window. Use when deciding what belongs in a prompt.
metadata:
  type: reference
  verified: 2026-12-12
  source: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
---

# Effective Context Engineering for AI Agents

Published 2025-09-29. The argument is that context is a finite resource with a limited attention budget, and that it spends down as it grows.

## The attention budget

A model has an "attention budget" that it draws on when it parses a large volume of context. As the token count rises, its ability to recall information accurately from that context falls. The post calls this context rot.

## The right altitude

A system prompt sits between two failure modes. One too specific does not guide anything, and one too generic gives the model nothing to hold. The right altitude is specific enough to guide and flexible enough to leave strong heuristics.

## Just in time retrieval

Agents keep lightweight identifiers, such as file paths, stored queries, and links, and load the data when it is needed. Primitives like glob and grep let the model navigate its own environment, which bypasses the problem of deciding in advance what to load.

## Structured note taking

For tasks beyond one window, the agent writes notes to a file outside the context window. A `NOTES.md` lets it track progress across a long task.

## Sub agents

A specialized sub agent works in its own clean context and returns a condensed summary, often 1,000 to 2,000 tokens.

## Compaction

A conversation nearing the limit is summarized and the summary replaces it. It is lossy. The agent continues with the compressed context plus a few recently accessed files.

## What this shelf takes from it

Identifiers instead of content, which is the whole reading path. Notes outside the window, which is the journal. A summary that returns from a fresh context, which is a contractor's reply. Compaction is not built yet, and memory is what will have to survive it. [shelf: kev/working-rules/token-efficient-agent-context]
