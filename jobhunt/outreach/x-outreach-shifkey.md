---
name: x-outreach-shifkey
description: Kev's X handle is @shifkey; profile fix plan before founder DMs;
  DMs are always sent manually by Kev, never automated
metadata:
  node_type: memory
  type: user
  originSessionId: sess_987494be-c55b-4735-8afc-defddec174f8
---

Kev's X/Twitter handle is **@shifkey** (also his git username; resume name is Sean Ruffolo, github.com/crategate). Profile checked live 2026-10-25 and it is NOT blank anymore, the old blank-slate note is dead. Current state: display name "SHIFKEY", bio "dev doing sec larps, trading, & making @AFHOio on solana", location "Desert Wasteland", joined March 2020 (6y account age), 431 followers, 10K posts, banner and avatar set. Recent posts are casual dev-life (Project Zomboid, eggnog, "LLMs still really suck at writing"). Verdict given to Kev, 2026-10-25: the account is fine for Solana founder DMs, it reads as a real crypto-native dev account with AFHO in the bio, nothing damaging visible. Remaining optional fixes before the first DM, display name does not bridge to "Sean Ruffolo" (fix or sign DMs with the real name), no pinned AFHO post so first impression is casual posts not the protocol, no website field showing afho.io.

2026-10-28 additions. There are TWO accounts in play, personal @shifkey and an AFHO account (the @AFHOio in his bio) that posts the AFHO announcer devnet events, proof of life for the protocol. A wave of crypto accounts recently followed personal, that follower graph is warm and exactly the small-builder lane that hires, check who they are and follow back the real ones. The full CT targeting playbook (saved searches, aggregator bells, reply-then-DM flow, engagement rules) lives at templates/x-playbook.md in the workspace, committed 2026-10-29. Kev asked how to target CT after seeing hiring talk there daily, the playbook is the standing answer.

2026-11-02, DM lane mostly closed. Kev reported that most people he has tried DMing on Twitter have their messages turned off. The flow is now reply-first, not reply-then-DM. A public substantive reply on a hiring post works on anyone regardless of their DM settings, is visible to the whole thread, and is the reference founders actually read. DM when a channel exists, reply when it does not, and a good public reply can get the founder to open the channel themselves.

2026-11-03 correction on the @crypto_vazima "confidential" posts. Full-text verification showed the two $350k Solana infra seats are recruiter posts by Stewart Wilson, apply lane is a LinkedIn DM to him, NOT an X reply, and the "$80M TVL DEX" post was a candidate showcase, a recruiter promoting a pre-vetted developer, not a job opening at all. Lesson folded into the daily-scan skill, never score an aggregator post from a search snippet, pull the full text first, recruiter candidate-showcase posts look like openings in snippets. Mechanics ruling 11-04, the webReader tool originally used for that verification is now untrusted, full text comes via plain WebFetch and WebSearch, see [[scan-verification-protocol]].

**Why:** Every founder DM references "just applied", and DMs from non-mutuals land in X's hidden requests folder, so the recipient clicking the profile is the moment that decides whether outreach works. With most DMs closed, the public reply IS the outreach, so it has to carry a true qualifying line, not noise. Also, automating DM sends via browser-use risks X anti-spam locks right when the outreach matters most.

**How to apply:**
- Profile fix plan (must happen before the first founder DM): display name "Sean Ruffolo" (bridges handle to resume name), bio crediting AFHO (afho.io) with anchor/token-2022/switchboard + github, location Las Vegas, website afho.io, non-default avatar (AFHO logo assets at ~/Documents/AFHOLOGO), and a pinned build-log style AFHO post (a 270-char draft was given in conversation 2026-10-24; lowercase-casual voice fits Solana CT).
- Never create a fresh "professional" account for him: zero history reads as burner, new accounts get DM-restricted.
- Never automate X DM sending, even with browser-use and approval. Draft DMs live in each application folder; surface the right draft at the right moment and Kev pastes it himself. Portal form filling via browser-use with his approval is fine (his explicit choice); DMs are the line.
- Keep @shifkey handle; pseudonymous handles with real display names are normal in the Solana ecosystem.

Related: [[pipeline-state-oct-2026]], [[felony-small-team-strategy]].
