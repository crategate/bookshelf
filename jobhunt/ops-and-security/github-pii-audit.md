---
name: github-pii-audit
description: 2026-12-10 audit of Kev's GitHub account crategate for personal
  data and secrets, then the history rewrite that stripped his personal email
  from every repo, all rewritten locally and waiting for Kev to push
metadata:
  node_type: memory
  type: project
  originSessionId: sess_8f373e04-13f7-4ec5-b0f0-16177c96a3fb
---

On 2026-12-10, the day after he published the Percolator report ([[percolator-trade-status]]) as the public repo `percolator-trade-malware`, Kev asked for a scan of github.com/crategate for his personal identifying information and IP addresses. I scanned 42 repositories (37 public, 5 private, the private ones being consolidated-testy-token, mbp-dts, buyer, volat, sb-ts), full history plus pull request refs, gists (none), profile fields.

Clean. No phone number, home IP, IPv6 of his, street address or ZIP, no private key blocks, no GitHub, AWS, Slack, Discord or Telegram tokens. Never print his personal Gmail address, see [[security-incident-triage]].

The email, fixed locally on 2026-12-10, not yet pushed when the session ended. It was the commit author email in 28 public repos and sat in file contents of PomoTui, atat-prac and pocket-scan (Cargo.toml authors, LICENSE, README), and in 41 commit headers of a public Codeberg mirror. Kev approved a history rewrite and said he pushes himself with the SSH key password. State at the end of the session:

- 34 GitHub repositories, 79 branches, rewritten to the noreply address. Zero occurrences of the email left in any file or commit header in any of the 41 local copies on disk. Verified branch by branch against backups, the only differences are the email in 28 files plus the intended report edits.
- Push sources are in `~/github-rewrite-2026-12-10/`, 18 fresh clones plus `PUSH-LIST.txt` and `push-all.sh` (pushes in order, stops at the first failure). The other 16 push in place, `~/dotfiles` for mbp-dts, the report repo, and 14 under `~/dev`. Every GitHub remote is SSH now (three were HTTPS and this machine has no credential helper). `~/.ssh/id_ed25519` is the key registered on the GitHub account.
- Seven older working folders with uncommitted work were rewritten in place with their staged, unstaged and untracked files byte for byte (plotter, power-packs-remix, sol/nyseh, testy-token/buyer, consolidated-testy-token plus its preview worktree, mainnet-afho). Method in [[git-history-rewrite-method]].
- Report repo: three other users anonymised in `evidence/support-funnel.md`, the internal note removed, the swap file dropped, the init commit replaced, his README edit committed. Still open there and never requested, the Windows account name visible in images 05 and 07, and `images/00-timeline.png` referenced but missing.
- mbp-dts (the dotfiles repo at `~/dotfiles`): a Gemini API key and eight WiFi survey captures from 2025-09-03 are out of history. His four uncommitted dotfile edits were left uncommitted. Whether he revoked that Gemini key is unknown.
- Codeberg. A public mirror `codeberg.org/shifkey/testy-token` (branches main, staking-start, check-update-fee) carries the same project as consolidated-testy-token with the old email in every commit header. A rewritten copy is at `~/github-rewrite-2026-12-10/codeberg-testy-token`. Codeberg over HTTPS needs his access token, or he deletes that repo in its settings.
- Backups of every repo as it was, bundles plus tars of uncommitted work, are in `~/github-rewrite-2026-12-10/_backups/` (mode 700, they hold the old dotfiles key and captures). Delete after he spot checks a few repos on GitHub.

Still exposed and untouched, because he did not ask for it. Four third-party API keys in public repos (market-status and earnings keys in feed-deploy, pda-from-feed and read-feed/.env plus private sb-ts, a trading-hours key and an Alpha Vantage key in read-feed/.env). A 64-byte Solana keypair in NYSEH/spl-trans.js, empty wallet, burned. The alias "michael pratt" with michael@deb.lan as commit author in profig, illumicon, illum-wrap, track-review, crateful and asm-site. A face photo as the avatar.

**Why:** He is job hunting under a professional name and keeps his legal identity apart, and the published report is the artifact employers open first. The rewrite was a force push on every repo he owns, so each piece was tested on a throwaway copy first and verified against an independent digest.

**How to apply:** First thing next time, check whether he pushed (compare a rewritten tip on GitHub with the local one), never assume it. After the pushes four things are owed. Set upstream tracking back in the rewritten clones, it was left unset on purpose so a `git pull` cannot marry the old history back in before the push. Ask GitHub Support to purge old commits still readable through pull request refs (crateful 37, consolidated-testy-token 24, PomoTui 8, tt-hook 1). Get the Codeberg mirror force pushed or deleted. Delete `_backups`. Warn him never to `git pull` or merge in a rewritten folder before its push. He should also turn on "Block command line pushes that expose my email" in his GitHub email settings, the gh token lacks the scope to do it. Audit method that worked: clone with --no-checkout, stream every blob with `git cat-file --batch-all-objects`, read commit emails with `git log --all --format=%ae`, and read published prose as well as pattern matching, partial handles in bot lines were invisible to the scanner.
