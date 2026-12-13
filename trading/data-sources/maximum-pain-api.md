---
name: maximum-pain-api
description: free option-chain sources — CBOE delayed-quotes JSON is the working
  primary (any listed-options ticker, full Greeks/OI); maximum-pain Lambda DEAD
  as of 11/7/26; Yahoo cookie/crumb fallback 429s at times; LSEG skill MCP tools
  are paywalled, route around them
metadata:
  node_type: memory
  type: reference
  originSessionId: sess_77eebd62-8f99-4485-97dc-348527e5700e
---

maximum-pain.com/options/{ticker} is an Angular SPA; its charts are fed by a public Lambda URL (found in the `main.*.js` bundle as `lambaUrl`):

- Full chain: `https://pqgrml4vtm7hstloil3hvtjw7i0vatrt.lambda-url.us-east-2.on.aws/api/options/csv/{TICKER}` (e.g. GME) — JSON array with bid, ask, last, totalVolume, openInterest, volatility, delta, gamma, theta, vega, maturity ("10/23/26"), type, strike.
- Other endpoints on the same host: `/api/options/straddle/`, `/api/options/maxpain/` (plus `maxpainpost`/`straddlepost` POST variants), `/api/chartinfo/`, `/api/history/MaxPain/`.
- GETs on maximum-pain.com itself only return the SPA shell — must hit the Lambda URL directly.
- Quirk: the `volatility` field is IV% × 100 (e.g. 6506 → 65.06%).
- Coverage gaps: MSOS and FSLR (checked 11/7/26) return a 16-byte `{"Message":null}` stub — high-volume tickers only; fall back to Yahoo options API.

CBOE delayed-quotes quirks learned 11/24/26 (55-symbol batch pull):
- Cloudflare blocks a bare `-L` + UA; need the full header set (Accept `application/json`, Accept-Language, Referer `https://www.cboe.com/delayed_quotes`, Origin `https://www.cboe.com`).
- Burst-fetching gets throttled — ~62 rapid curls all silently failed; paced Python urllib at ~1.6s/req with retries worked.
- Persistent 403 on specific symbols often means "no options file" — delisted names (CYBR, gone after PANW acquisition 2/26) and some ETFs (EIS, NVIR, COW) 403 forever while siblings succeed.
- Per-symbol staleness is real: CLH and HELE files showed Friday's close while MSFT/GLD fetched same-minute showed Tuesday's. Check `data.last_trade_time`; cross-check underlying vs stockanalysis.com (WebFetch-friendly, gives price/52w range/mcap/PE — Yahoo v8 chart and stooq CSV both failed 11/24/26).
- Units are inconsistent within a file: per-option `iv` is a decimal fraction (0.28 = 28%) while top-level `iv30` is already percent (24.5).
- Option symbols embed yymmdd with BOTH '26' and '27' prefixes — a parser matching only '26' silently drops all 2027 expiries (CLH had Jan/Apr/Jul '27).
- Sandbox gotcha: `cd` + `mkdir` in one compound command broke subsequent `-o` file writes once; curl to absolute /tmp paths instead.
- Expiry availability varies: ETF/monthly-only names (CORN, TTEK, ESLT) may have Dec-18 only plus monthlies; ISRA options exist but show 0/0 quotes with 0 OI — dead, short the stock instead.

Free source of live-ish option chains with Greeks and open interest for analysis without brokerage APIs. Analysis scripts using it: `gme_1023_chain.py`, plus `gme_roll_analysis.py` (Black-Scholes saturation/roll triggers) in the default workspace. Related: [[kev-gme-options-trader]], [[iowa-lead-azide-detonation-trades]].
