---
name: launch-opsec-audit-2026-10-29
description: 2026-10-29 launch opsec audit — flow itself clean; top gaps = ALL
  Squads member keys on one VPS + NO FDE laptop; firejail NO, cold-gen of role
  wallets NO; perms + mode-0o600 code fixes offered, kev's go PENDING
metadata:
  node_type: memory
  type: project
  originSessionId: sess_b145e910-1c1e-429d-ad23-09a05c52e047
---

2026-10-29 full opsec audit of the launch flow (deploy-wizard + all scripts), from kev's "how do I secure the launch / buyer & launch-auth keys" ask. Verdict: the flow is well-designed; the exposures are AROUND it. Skills used: solana-auditor + zz-code-recon.

**How wallets work (verified in code):** deploy-wizard.ts makes 3 fresh role wallets/instance (launch/buyer/keeper) via `solana-keygen new --no-bip39-passphrase --outfile keys/<role>.json` — phrase shown once + confirm-a-word, files 600. Scripts print pubkeys ONLY everywhere (manifest + .wizard-state pubkeys-only; grepped every secretKey site). BUYER_WALLET_KEY duplicated into .env as JSON byte array (upsertEnv, deploy-wizard.ts:506). Calling wallet = solana CLI id.json funds all three roles. Post-launch: auths → Squads vault → renounce trio.

**Findings ranked (jev 0.55 vs 0.36 near-tie for top two):**
1. ALL Squads member keypairs co-located as root on ONE internet-facing VPS (alongside the keeper) — a single VPS breach defeats the M-of-N that will hold mainnet program auths until renounce. Fix: member keys OFF the VPS (yarn squads signs via RPC from the PC; VPS needs only keeper), split PC + encrypted offline media / a hardware-wallet member (Squads supports) so no one machine reaches threshold.
2. NO full-disk encryption (plaintext ext4 /) on the M1 Max that holds funded keys and, on launch day, the calling wallet with the full raise. Fix: LUKS at reinstall if the asahi-debian path supports it, else a LUKS container for key material (~/.config/solana, keys/, .envs, goodMintVanity.json) with symlinks, mounted only while launching. Context: ~/.config/solana/compromised/ (June 2026) = kev already quarantined a key once.
3. Perms: consolidated .env is 644 and holds BUYER_WALLET_KEY + X/TG/Helius tokens; buyer/.env 664; testy-token.json (repo root!) 664; shell umask 002 → every script-written key file lands 664. Fix: chmod 600 sweep + `umask 022` in ~/.zshrc + 3 code one-liners `fs.writeFileSync(..., {mode: 0o600})` at deploy-wizard.ts:143 (upsertEnv), :535 (devnet mint), mint-create.ts:61. OFFERED to apply — kev's go PENDING (audit stayed read-only).
4. LOW: keygen phrase stays in foot scrollback (~1000 lines, in-memory only, dies with the window; foot has no disk scrollback; NO clipboard-history daemon on the system — verified). Mitigation: run wizard in a dedicated foot window, close it when done; close OBS/screen-share.
5. LOW: loose keypairs scattered — testy-token.json + Gw2KC4KufRjA….json in testy-token root, archived-keypairs/ + archived-keypairs-2026-10/ (devnet program keys), first-mainnet-claimed-token-keypair.json in target/deploy. Consolidate into the encrypted offline archive, 600 everywhere. goodMintVanity.json (future MAINNET mint, permanent identity) = keep offline until the wizard asks for it + paper copy.

**Verified clean (don't re-litigate):** git history in BOTH repos never committed keys/env; dev repo PRIVATE (crategate/consolidated-testy-token), mainnet-afho PUBLIC intended; .gitignore covers keys/ + .env + .wizard-state.json; svps structurally excludes buyer/keys/ and the consolidated .env (syncs only idl/types/app-public/src/lockfiles); no sshd listening on the laptop, no swap; la.json 400.

**Question verdicts (jev-calibrated):**
- firejail NO (0.09 it helps) — setuid CVE history, X11-era isolation, weak under Wayland, untested aarch64. Browser isolation via flatpak'd Brave or a dedicated profile instead.
- Cold-gen of the 3 role wallets NO (0.13) — they're generated unfunded and the launch machine must hold plaintext keys to sign anyway; the wizard's on-machine keygen is the right shape. Dedicated launch-user account = tossup (0.49 vs 0.38), optional.
- Brave+Backpack = trading only; NEVER import launch/buyer/calling seeds into Backpack (not even to peek at balances — use explorers). Squads ops via the yarn squads CLI, not browser-wallet import; clean browser profile (no extensions) for exchange + Helius + any Squads web app use.
- Custody plan: buyer's liquid half (~1.5% supply) → transfer to a hardware-wallet ATA post-launch (retires the hot file; bundle needs a file key only AT launch); calling wallet fund just-in-time + sweep remainder back to exchange right after the funding phase goes green; launch-auth key worthless post-rotation+renounce → encrypted offline archive. 10-29 refinement: the STAKED half is key-bound — buyer.json stays a CLI signing key until the last lot exits, then retires; full interaction pattern in [[afho-buyin-holdings-management]].

**Launch-day runbook deltas:** fixes + `apt full-upgrade` the day before → dedicated foot window for `anchor run deploy`, paper the 3 phrases → fund calling JIT, sweep after funding green → close the foot window when done (kills phrase scrollback) → rotate auths from the PC with split member keys, scp keeper, archive keys/ encrypted.

Related: [[mainnet-deploy-repo-split]], [[squads-devnet-rehearsal-2026-09-30]], [[upgrade-authority-renounce-decision]], [[afho-buyin-holdings-management]], [[user-kev-sol-launcher]].
