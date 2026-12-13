---
name: web-search-fallbacks
description: WebSearch MCP rate-limits (429) in this workspace; DuckDuckGo HTML
  via web_reader is the working fallback; Agent-tool subagents also break
  here, do web research directly
metadata:
  node_type: memory
  type: reference
  originSessionId: sess_3b11b3b5-9d1e-4d6e-b7f7-ae65935be509
---

The built-in WebSearch tool in this workspace hits persistent 429 rate limits ("Rate limit reached for requests", 2026-11-26, failed 6/6 on a fresh session). The `web-search-prime` tool that auto-suggests itself as fallback returns "No links found" and is useless.

**Update 11/28/26:** built-in WebSearch worked — 4/4 queries in one session returned full results, no 429s. The block may have cleared or is intermittent, so try WebSearch first and keep the DDG-via-web_reader route as the fallback for when it 429s again.

**Working fallback:** `mcp__web_reader__webReader` pointed at `https://html.duckduckgo.com/html/?q=...` (URL-encode the query). This plain-HTML endpoint parses cleanly, honors `site:` and `OR` operators, and reliably returns result titles, URLs, and snippets. Direct `webReader` fetches of product pages and forum threads also work (ewheels.com, 555eucriders.com, forum.electricunicycle.org all fetched fine). For video hunting, DDG for `youtube.com/watch` URLs with the query terms, then cite title + watch URL. YouTube page fetches via webReader can themselves 429, so prefer DDG results over crawling YouTube.

**Also broken: subagents (11/27/26).** The Agent tool (general-purpose subagents) failed in this workspace — one run returned `Internal Network Failure`, another was cancelled mid-run — and Kev said "Continue work without subagents. they are breaking and not making progress." Do web research directly in the main thread with webReader in small parallel batches. Note the webReader service itself starts rate-limiting and erroring after roughly 14-16 fetches in one session, so pace large research jobs across calls.

Related: [[price-history-data-sources]], [[maximum-pain-api]] (same pattern of recording which data routes actually work).
