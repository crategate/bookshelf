---
name: x-age-filter-extension
description: Kev's idea (Oct 31 2026) for a Chrome+Firefox extension hiding
  X/Twitter posts from accounts younger than a user-set age; architecture and
  lift analysis done, no code yet
metadata:
  node_type: memory
  type: project
  originSessionId: sess_7a64efea-6858-4757-aaa7-4092cc23b0e7
---

Kev wants a Chrome + Firefox extension that hides all X/Twitter content (replies, accounts, retweets) from accounts under a user-defined account age. As of Oct 31 2026 it is idea stage, planning questions asked, no code written and no build decision confirmed.

Key conclusions from the Oct 31 2026 analysis:

- Market gap verified: no existing extension does account-age filtering. Closest prior art is insin's Control Panel for Twitter (github.com/insin/control-panel-for-twitter, open source, 100k+ users). Its script.js (main-world fetch wrapper) + content.js + dual MV2/MV3 manifest layout is the pattern to crib from.
- Architecture decided, session piggyback (jev-confirmed dominant over a paid-API backend at 0.88): no login flow, no OAuth, no backend, no API keys. It rides the user's existing x.com login. Only requirement is the user is logged into x.com in that browser.
- Account age is NOT in the tweet DOM, only on profile pages. Two data sources:
  - Passive sniffing: main-world script wraps window.fetch and harvests handle -> created_at from the GraphQL responses the page itself fetches (timeline/TweetDetail/search responses include each author's legacy user object with created_at). Zero extra requests.
  - On-demand fallback: call the UserByScreenName GraphQL endpoint with the user's cookies + the public bearer token hardcoded in X's web client. Rate limits per-user, roughly tens of calls per 15 min, so a persistent browser-storage cache is required.
- Hide mechanic: content script MutationObserver on article[data-testid="tweet"], extract handle, display:none. Reply threads nest in the DOM, so hiding a reply hides its whole subtree. X virtualizes/recycles tweet nodes, so re-validation is constant.
- Open design question flagged to Kev: for retweets, filter on the original author's age vs the rebroadcaster's (bot filtering wants the original author).
- Lift: core mechanic is a weekend, polished cross-browser store-ready v1 is 3-6 weeks part-time (jev-scored Medium at 0.94). The real long-term cost is X UI churn maintenance, a few breakages per year.
- Build order given: (1) Chrome MV3 skeleton with hardcoded handle->date map to prove hiding, (2) fetch-interception harvester + storage cache, (3) UserByScreenName fallback + options page (age slider, whitelist, per-surface toggles), (4) Firefox manifest/polyfill pass + store listings.
- Distribution: Chrome Web Store has a one-time $5 developer fee, Firefox AMO is free. Extensions doing far more invasive things have lived on both stores for years.
