---
name: frontend-state-mgmt-assessment-2026-11-04
description: 2026-11-04 app/ state-mgmt modernization — IMPLEMENTED on branch
  `state` (3 commits); zustand stores + finished Query migration; NOT merged,
  NOT deployed; educational report in docs/state-management-notes.md
metadata:
  node_type: memory
  type: project
  originSessionId: sess_88017535-8e67-48d5-bc6f-ca6382036fcc
---

2026-11-04: assessed then SAME-DAY IMPLEMENTED (kev gave the go). All on branch `state` of consolidated-testy-token, NOT merged to main, NOT deployed. Commits: `cc7e295` (Query island migrations), `f6f80b8` (zustand stores replace both contexts), `f191f47` (docs). Educational walkthrough for kev (zustand beginner) at `docs/state-management-notes.md` — read that before touching the architecture.

**New architecture (was: ChainDataProvider + TxResultProvider contexts):**
- `app/src/state/txResultStore.ts` — 20-line zustand store (teaching example, annotated); TxResultModalHost in TxResultModal.tsx subscribes; useTxResult() same signature.
- `app/src/state/chainDataStore.ts` — chain-data store; refresh action invalidates ['chainSnapshot'] by PREFIX (RefreshKey param kept vestigial for call-site compat).
- `app/src/state/ChainDataSync.tsx` — null-rendering component mounted once in main.tsx; ALL the old provider machinery (batched snapshot query, WS subs, 5s invalidate throttle) moved verbatim; writes a decoded slice to the store ONLY when its raw account BYTES changed (bytes ride in the queryFn result) → quiet 30s poll = zero re-renders app-wide.
- `context/useChainData.ts` = a `useShallow` shim over the store (old signature intact → 14 call sites untouched); SiteNav HeaderTicker = the direct-selector exemplar (`s => s.livePrice`).
- `lib/queryClient.ts` — QueryClient moved out of main.tsx so store actions import it (no circular dep). Provider stack now wallet adapter + Helmet + QueryClient + Router only.

**Query migrations:** useWalletActivity → useInfiniteQuery (pages carry their own merged-sig queue + before-cursors; AbortSignal replaced the epoch-counter guard; progress streams via an onProgressRef); useTokenBalance → staleTime-Infinity query + WS push via setQueryData (zero RPC after first read); Records + SupplyStakeChart share one ['records'] key (chart reshapes via `select`); OfferLists balances → ['deskBalances', wallet, 'ready'|'none'] refetchInterval 15s (stable-string key kills the interval-recreation bug class). zustand@5.0.16 added.

**Verified:** npm run build green; eslint zero NEW findings on touched files (repo carries 47 pre-existing react-hooks-v7 errors, equal before/after); GUI pass on devnet green across landing/records/offer-desk/activity/landing-wallet — StakeForm balance matched an independent RPC read exactly, window.__errs clean everywhere.

**Why:** kev's goal is skill-building; the code is deliberately annotated as a zustand crash course (five-idea structure in the doc, recipes + anti-patterns at the end).

**How to apply:** new UI state → copy txResultStore.ts; new chain slice → add to ChainDataState + decode in ChainDataSync + add bytes to the RawSet guard; never copy query data into a store as a second cache; still no jotai/valtio/signals (React 18.3.1 pin). See [[activity-page-the-tape]] for the infinite-query rewrite of the tape and [[kev-no-changes-on-main]].
