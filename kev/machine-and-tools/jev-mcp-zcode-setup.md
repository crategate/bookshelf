---
name: jev-mcp-zcode-setup
description: Jev MCP (typesafe.ai judgment tools) installed at user scope for
  ZCode; where everything lives and how to maintain it
metadata:
  node_type: memory
  type: reference
  originSessionId: sess_6434631a-20da-4931-a5c3-f45783422309
---

Jev MCP installed 2026-09-26 across all three coding tools, each with its own script copy + jev-usage push in its global instructions (the fix for models never calling the tools):
- **ZCode**: server `jev` in `~/.zcode/cli/config.json` → `mcp.servers`; script `~/.zcode/cli/mcp/jev_mcp.py`; key in `~/.zcode/cli/mcp/.env`; push in `~/.zcode/AGENTS.md`
- **Kimi**: server `jev_server` in `~/.kimi-code/mcp.json` (absolute `/usr/local/bin/python3`); script `~/.kimi-code/jev_mcp.py` updated to patched v1.3.0 (old saved as `.bak-pre-patch`); key already in `~/.kimi-code/.env`; push in `~/.kimi-code/AGENTS.md`
- **Codewhale**: canonical upstream script `~/.codewhale/mcp/jev_mcp.py` (kev maintains it; has `enabled_tools` + `required: true` in `~/.codewhale/mcp.json`); push in `~/.codewhale/instructions.md`
- Script fallback order per copy: env var → own tool's `.env` → `~/.codewhale/.env`. If kev patches codewhale's again, re-copy to zcode + kimi.
- Tunables via server `env` block: `JEV_API_URL` (api.typesafe.ai/v1/systemone), `JEV_MODEL` (jev-latest), `JEV_TIMEOUT` (15s), `JEV_RETRIES`, `JEV_DEBUG`
- Verified live from zcode + kimi copies: all three tools (decide/choose/score) return calibrated answers
- 2026-09-28 audit: registration + schema injection WORK in zcode (tools visible every request), but the model made ZERO jev calls across the 3 most recent sessions (transcripts in ~/.zcode/cli/rollout — grep for tool_use with name mcp__jev__*; schema mentions ≠ calls). The AGENTS.md push alone doesn't reliably trigger usage; kev may need to prompt for it explicitly per session.
- 2026-09-28 later same day: push DID work unprompted in the CRE-pivot session (4 jev calls; decide + score gave well-calibrated verdicts). GOTCHA: `jev_choose` rejected the `options` payload 3× with "options is required: a map of 2-255 label -> description" even when passed as a proper JSON object — parameter-serialization bug from the zcode harness. Don't retry; fall back to `jev_decide` with a TRUE/FALSE dominance framing ("X dominates Y and Z").
- 2026-10-15 upstream sweep (post first public docs): official docs live at **docs.typesafe.ai** (index at /llms.txt); API primitives are Choice/Score/Noul, single call = one state + many questions evaluated in parallel. Upstream model `jev-latest` now = **jev-1.13** (what responses report) — local script v1.3.0 config still matches (`{model, state, questions}` at /v1/systemone), nothing needed changing. An active open-source **jkudish/jev-mcp** server (MIT, Node 22, ~533★) exposes 12 tools (verify, screen, noul, find, rerank, classify, decide, compare, extract, audit, review, gate) incl. a review/gate flow for diffs and an installable agent skill — migration is a pending kev option, would add diff-review + injection-screening to the harness. zcode AGENTS.md push refreshed 2026-10-15 with atomic-question + combine-in-code guidance from the official docs.

Related: [[user-kev-sol-launcher]]
