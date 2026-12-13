---
name: brave-control
description: How to control a real Brave from outside. Google's chrome-devtools-mcp
  points at any Chromium binary or attaches to a running one, and newer Brave
  needs a one-time authorization
metadata:
  type: reference
  verified: 2026-12-11
  source: https://developer.chrome.com/docs/devtools/agents/get-started/configuration
---

# Controlling Brave from outside

## What exists

Google's `chrome-devtools-mcp` drives any Chromium-based browser. There is no Brave-specific flag. Two options do it.

- `--executable-path /path/to/brave` launches Brave directly.
- `--browser-url http://127.0.0.1:9222` attaches to a browser already running with `--remote-debugging-port=9222`, which keeps the logged-in profile.

Brave is Chromium, so the DevTools Protocol is the same as Chrome's. Any DevTools Protocol client works too, which is the route a Rust harness takes.

## Gotchas

- Newer Brave versions require authorizing remote debugging once at `brave://inspect/#remote-debugging`.
- Chromium blocks remote debugging on the default user profile in recent versions. Plan on a dedicated profile directory for agent-driven sessions.
- A community project named BraveMCP does the same job as a local MCP server for the already logged-in Brave.

## The boss's rule on browser windows

Never pop headed browser windows on his active sway workspace. Default to headless. A headed run needs explicit approval for one run at a time. See `kev/working-rules/no-browser-windows-on-active-workspace.md`.

## Plan for Sweaty Shop

A small MCP client lets the Shop use `chrome-devtools-mcp` and every other MCP server the boss already runs. That client is the first job after the MVP.
