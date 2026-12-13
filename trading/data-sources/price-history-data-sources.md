---
name: price-history-data-sources
description: Free daily OHLCV price-history sources tested from this box
  11/25/26 — Yahoo v8 chart API works but burst-429s, Binance.US works,
  Binance.com geo-blocked, stooq JS-walled, CoinGecko public range-limited,
  cryptocompare key-walled
metadata:
  node_type: memory
  type: reference
  originSessionId: sess_82b74128-16b8-4109-81eb-0086ad63b362
---

Tested 11/25/26 while prepping the [[harmonic-patterns-research-project]] data basket (equities/ETFs/crypto/FX, daily bars):
- Yahoo v8 chart API (query1/query2.finance.yahoo.com/v8/finance/chart/SYM?range=max&interval=1d) — works with a plain Firefox UA, full JSON OHLCV. A single call succeeded, but an 18-symbol rapid loop all failed with "Too Many Requests" 429. A patient fetcher (20s between symbols, up to 8 tries alternating query1/query2, 45s+15·n backoff) was written but killed before any success, so the pacing recipe is unconfirmed — treat as needing re-testing.
- Binance.com API: geo-blocked from this location. Binance.US (api.binance.us/api/v3/klines) works fine — free crypto daily history, no key needed.
- stooq.com CSV endpoint: JavaScript browser-check wall, dead for curl.
- CoinGecko market_chart: public API now range-limited (error 10012 on days=max).
- cryptocompare histoday: 401, API key required now.

Planned basket (not yet fetched): SPY, QQQ, IWM, AAPL, MSFT, NVDA, AMZN, META, TSLA, JPM, XOM, KO, GME, FSLR, BTC-USD, ETH-USD, EURUSD=X. Sandbox: Python 3.13.7 + numpy 2.5.3, no matplotlib installed. For option-chain sources see [[maximum-pain-api]] (separate problem).
