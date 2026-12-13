---
name: scan-verification-protocol
description: Scan verification rules set 2026-11-04 after ghost-row day,
  webReader tool UNTRUSTED (cached, hijacked, injected content), live means
  posting page clean via plain WebFetch, jobs.solana.com reposts get new IDs, no
  filler rows, empty tables valid, Kev "add a reminder" means remind him never
  automate
metadata:
  node_type: memory
  type: feedback
  originSessionId: sess_f4824702-a7ec-4558-8884-ca7dd016c25a
---

Set 2026-11-04 after Kev's "wtf, is the process rotting" correction. The morning leads file that day contained two ghost rows and the previous days' quality had been falling.

**Tool trust.** The webReader tool (mcp__web_reader__webReader) is UNTRUSTED for this workspace. On 11-04 it served an October cache of cryptojobslist while Kev's live November page showed one role, rendered a closed Triton One posting as live, returned a hijacked Grass row that was actually a betterhop.com Delhi template, and returned an injected foreign string on a Sphere fetch. Verification runs through plain WebFetch and WebSearch only.

**Live-checking rules.**
- A role counts as live only when its own posting page fetched by plain WebFetch shows no no-longer-accepting banner. And a posting page rendering full text proves nothing alone, zombie listings render after closing (Triton). Cross-check against the company's board page or a search when surprising.
- jobs.solana.com reposts get NEW posting IDs while old IDs keep showing closed (Sphere Customer Success reposted 11-04 as ID 98938506, every 6-month-old ID still reads closed). Search hits on old closed URLs prove nothing, check the board index for the current ID.
- The jobs.solana.com index shows only the first ~20 of ~450 rows and the view can be a stale slice, re-pull fresh each scan. Fresh postings (Sphere repost, FBYT, Backpack) were invisible to every earlier scan because of this.
- Ashby posting API (api.ashbyhq.com/posting-api/job-board/org-slug) remains the most reliable source for Ashby companies.
- Never score an X aggregator post from a search snippet. Recruiter candidate-showcase posts look like openings in snippets (the $80M TVL DEX misread, 11-02).
- A listing whose body renders empty is a broken listing, never row it. The Backpack custody Rust seat got rowed at a 4 on 11-04 despite the empty-body flag, Kev called it out, the seat was skipped for the broken posting.
- Search indexes lag in both directions. marginfi's Rust seat was "active" in search while its posting page showed a 6mo-old closed banner. The posting page is the arbiter, always.
- The productive deep lane is direct team-board pulls via the Ashby posting API. When the surface looks bare, sweep small-team boards this way, Squads' two anywhere-remote seats (score 5, best lead in two weeks) surfaced the same night Kev asked "is that all??". Slug misses are cheap 404s, but generic slugs can resolve to unrelated companies, "phoenix" hit a Canadian pharmacy chain, so confirm the company name in the returned JSON before rowing anything.

**Output discipline.** An empty lead table is a valid day's output. Never pad with fallback-lane filler to look productive, Kev applied to none of the 11-02 suggestions and called the fallback rows bad fits. Dedupe rules make late-week tables thin by design, that is the process working, not a failure to fix with filler.

**Reminder vs automation.** When Kev says "add a reminder" he means a reminder for HIMSELF to work a lane manually. The 9am automation built 11-03 on a misread of that ask was deleted 11-04 after he flagged it. X and cryptojobslist are reminder-only lanes, see [[manual-search-lanes]].

**Why:** Two straight days carried rows that were not real jobs, and each correction cycle cost more of Kev's trust than a thin day would have. The rot diagnosis he asked for, partial stale board view plus unverified snippet and cache scoring plus dedupe pressure answered with filler.

**How to apply:** Run every daily scan under these rules, they are also banked in the repo (sources.md and the daily-scan skill), the memory exists so a fresh session never re-adopts the webReader tool or re-pads a thin table. When Kev reports a row is dead on his live view, kill it and trust his view over any fetch.

Related: [[pipeline-state-oct-2026]], [[manual-search-lanes]], [[x-outreach-shifkey]].
