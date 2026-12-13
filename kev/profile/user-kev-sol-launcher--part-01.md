---
name: user-kev-sol-launcher--part-01
description: kev is a solo developer launching his own token (AFHO, "testy-token" repo: Token-2022 + Light Protocol...
metadata: node_type: memory type: user originSessionId: sess_a9b1249c-ca3f-4fed-ad55-b61eb2b40b9e
part_of: user-kev-sol-launcher
part: 1 of 2
---
kev is a solo developer launching his own token (AFHO, "testy-token" repo: Token-2022 + Light Protocol compression, custom Anchor programs, Raydium CPMM, Switchboard oracles). The buyer bot runs detached on a root VPS ("kepkep", 77.223.214.200), synced via rsync over SSH; SSH idle-drops (broken pipe) are known and tolerated via nohup/start.sh. He is audit/screener-aware (dev-buyin flags) and sniper-aware (fear of being front-run or "sabotaged by a controlling volume bot"), and prefers pragmatic middle-ground solutions over maximal ones. Solid in TS/Anchor workflows, but benefits from RPC/infra concepts being unpacked (e.g. asked whether WebSocket subscriptions are a Helius feature; assumed a 5-wallet Jito bundle would be invisible to screeners).

Iteration style: tests the buyer end-to-end by re-minting a whole fresh devnet launch each run (only `BASE_MINT` changes — auto-filled by `scripts/sync-buyer-config.ts`). Wants measured observability, not vibes — asked for block-timing precision analysis ("need to know for next ones") and a completion message when all 5 fills land.

Wallet: connects to the AFHO site with Backpack (noted 2026-10-12; a devnet Backpack key also exists from the CRE-oracle work) — assume Backpack when reproducing wallet-connected flows. Backpack runs as an extension in Brave, his daily trading/dev browser.

Machine/environment (noted 2026-10-29): MacBook M1 Max (aarch64) running Asahi Debian, sway/Wayland, foot terminal (minimal config, no disk scrollback). Launch scripts run from foot on this single-user daily-driver laptop. As of 2026-10-29 it has NO full-disk encryption (plaintext ext4 root), shell umask 002, gnome-keyring running, no sshd, no swap, no clipboard-history daemon — top physical-disk exposure in [[launch-opsec-audit-2026-10-29]].

2026-09-19 additions (oracle-migration design turn):
- **AFHO identity constraint:** "reacts WITH the market" is the entire point of the project — rejected a purely deterministic hardcoded-calendar oracle on identity grounds, not just technical ones. Any architecture that turns the protocol into a static schedule is a non-starter.
- **Design bar, both directions:** no obvious lynchpin ("I wouldn't want to put my money into something with an obvious lynchpin" — this killed the self-run TEE oracle: single-VPS liveness fails it), but ALSO rejects overengineered governance ("maybe making the calendar a data source is contrived & overengineered"). Wants right-sized decentralization: minimal machinery whose trust story he can explain, not maximal decentralization for its own sake. Briefly wobbled on whether heavy decentralization is worth it for marketing, but the lynchpin instinct won.
