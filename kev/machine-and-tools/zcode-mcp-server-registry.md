---
name: zcode-mcp-server-registry
description: ZCode MCP servers register in ~/.zcode/cli/config.json (jev = local
  stdio python script); `zcode mcp list` just launches the Electron desktop app
metadata:
  node_type: memory
  type: reference
  originSessionId: sess_3321b627-6264-4334-aa75-71f005f22806
---

MCP servers for this ZCode install register in `~/.zcode/cli/config.json` under `mcp.servers`. That is the only MCP config — `~/.zcode/v2/setting.json` and `~/.zcode/v2/config.json` have no MCP keys, and no `.mcp.json` exists in the workspace. Only entry as of 11/2/26: `jev` (type stdio, `python3 /home/kev/.zcode/cli/mcp/jev_mcp.py`, enabled, timeoutMs 45000); its TYPESAFE_API_KEY lives in `~/.zcode/cli/mcp/.env`. Adding a server = one JSON block there plus a launch script or npx command, no app restart procedure discovered yet.

Gotcha: `/usr/bin/zcode` is the Electron desktop launcher — `zcode mcp list` does not work as a CLI subcommand, it just opens the app.

Standing offer (made 11/2/26, not yet accepted): build a local `optionchain` MCP server in the jev pattern exposing Yahoo chain fetch + Black-Scholes Greeks/IV solve, so future sessions get options data as a first-class tool instead of rebuilding the cookie/crumb handshake. Data recipe in [[maximum-pain-api]].
