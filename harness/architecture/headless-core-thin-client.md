---
name: headless-core-thin-client
description: Codex and Pi both run a headless agent core with the TUI as a thin
  client over a protocol, so other interfaces can drive the same engine
metadata:
  type: reference
  verified: 2026-12-11 (Pi README). Codex layout from prior knowledge, not re-verified.
  source: https://github.com/earendil-works/pi-mono
---

# Headless core, thin client

## Pi

A monorepo under the `@earendil-works` scope that calls itself a minimal, extensible agent harness you can make your own.

- `pi-agent-core`. Agent runtime with tool calling and state management, separate from the UI.
- `pi-tui`. A standalone terminal UI library with differential rendering.
- `pi-ai`. A unified multi-provider LLM API.
- `pi-coding-agent`. The CLI that ties them together.
- Also `pi-telemetry` for vendor-neutral telemetry contracts and `pi-durable` for a durable conversation and task runtime.

The same core is driven four ways. Interactively in the TUI, automated through print or JSON mode, controlled over RPC, or embedded through the TypeScript SDK.

It deliberately leaves out subagents and plan mode and expects users to add what they need. Customization comes through extensions, skills, prompt templates, and themes, bundled as packages and shared through npm or git.

It ships no built-in permission system. It runs with the launching user's permissions and recommends sandboxing, for example Docker or a micro-VM.

## Codex

The open source CLI at `openai/codex` is a Rust workspace. Not re-verified on 2026-12-11.

- A `core` crate holds the agent loop, tool execution, session state, and configuration.
- The TUI is a thin client over core.
- An `exec` crate covers non-interactive use.
- An `app-server` crate exposes core over JSON-RPC on stdio or a WebSocket, so IDE extensions and web clients drive the same engine through a versioned protocol.
- Subagents run as separate sessions, and the logic moved from the TUI into core.

## What Sweaty Shop takes from it

The core is a headless crate with no TUI dependencies. One task per agent. Everything that happens is an event on an append-only log, and the TUI is a thin client that reduces events. A headless mode and a way for other programs to drive the engine follow from the same seam.
