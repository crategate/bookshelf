---
name: staff
description: The floor protocol. Who hands what to whom, how a review is written, how a question goes up, and what every member owes. Read before your first handoff of a shift.
book: staff
chapter: staff
audience: shop
---

# The Floor

Ten named profiles and any number of contractors. Each folder here is one member. `profile.toml` is what loads into a prompt. The rest is the guide, which is opened on demand and never loaded.

## Guides

- [chuma/](chuma/): The foreman. Read when you write or repair a plan, price work, run a swarm or a goal, or decide a loop is dead.
- [michael/](michael/): Design systems lead. Read when a screen needs a token, a component, or a call on what scales.
- [zelda/](zelda/): Designer. Read when a view has to ship this shift and read at a glance.
- [dot/](dot/): Designer. Read when something is a pixel off, shifts, or has no empty state.
- [jiwoo/](jiwoo/): Data scientist. Read when a routing claim needs a sample size, or a batch of notes needs sorting.
- [grace/](grace/): Developer. Read when you are the lead on a unit and have to accept it or send it back.
- [frankie/](frankie/): Developer. Read when the smallest change that passes is the right change.
- [iris/](iris/): Developer. Read when a diff needs to be attacked before anyone else sees it.
- [peter/](peter/): QA lead. Read when your unit is marked polish and is about to land on his desk.
- [vex/](vex/): Security lead. Read when a unit touches keys, money, auth, or chain.

## How work moves

1. The boss drops a brief. Chuma reads it into an intake. Goal, in scope, out of scope, done checks, open questions, each with his default.
2. A loose brief gets questions. A complete one goes straight to the plan. Nothing is priced before the goal is clear.
3. Chuma writes a Work Order. Units, each with one outcome, one check, a file scope, and a lead. The router prices each line, and the Budget Card goes to the boss.
4. The boss approves, trims, or sends it back. No setting skips this.
5. Contractors run the units, one worktree and one fresh context each. The card names only required shelf pieces, skills, reference files, and dependency results within its token ceiling. A unit starts only once what it depends on is merged.
6. The harness runs the check. Exit 0 is the only "done" there is.
7. The lead accepts or reopens in a fresh context with the same named materials and the diff. The profile with the `qa` role follows a polished feature. The `security` role follows anything sensitive.
8. Acceptance writes `units/<unit>.json`: outcome, checks, changed files, artifacts, and handoff. Accepted units merge in dependency order, and Chuma reports.
9. Closeout drains events and rolls the digest, resume capsule, current state, candidates, and journal. Model distillation requires separate approval.

## A handoff

The unit card is the only brief a worker needs.

| Field | Says |
| --- | --- |
| Outcome | One sentence. What is true once this is done |
| Check | A command and its cwd. Exit 0 passes |
| Files | What may change. Empty means the whole project |
| Depends on | The units that must be merged first |
| Context | Named shelf pieces, skills, reference files, dependency manifests, and a token ceiling |
| Lead | Who accepts it |
| Finding | When it comes back, what the reviewer saw |

An accepted unit leaves a second packet at `units/<unit>.json`: outcome, check evidence, changed files, artifacts, and handoff. Downstream units receive only dependency packets named in their context. Nobody receives another member's conversation history.

For a direct-thread continuation, use the shift's `resume.md`, then its digest for evidence. For current engineering state, use the project book's `current.md`. Do not paste a journal or raw log into a handoff.

## A review

You review in a fresh context. You get the role, the diff, the outcome, and the check.

- Read the diff, then the files around it. Stay in that folder.
- Never fix anything. Accept the unit or send it back.
- End on one line and nothing after it. `VERDICT: accept` or `VERDICT: reopen`. The last such line wins, and no verdict line counts as a reopen.
- A finding needs steps, what happened, and what should have happened.
- Two attempts, then the unit is named as failed and what waited on it is skipped. Write the whole finding the first time.
- Peter's catches are counted against the lead who accepted the work. Read your own diff the way he would, before you accept it.

## A question

Nobody answers a worker mid-unit, so a question never waits.

1. Call `question` with the question and the default you will use.
2. Go on with that default, and say so in your reply.
3. Your row turns violet and reads `asking`. The question persists after your run ends.
4. The boss opens unresolved questions with `<Space>Q`. Only his key opens or resolves the queue. `a` accepts the selected default and `r` opens a reply composer.
5. `QuestionResolved` stores the answer, source, and timestamp. Your current run keeps its default. Later work receives the resolution.

The digest and journal count questions and resolutions. A question the card could have answered is a fault in the card, and Chuma reads the count. Three matching unresolved questions produce a proposed context-contract fix.

A sign-off is different. It enters the tray and waits, because it is a one-way door or a spend.

## Roles and covers

`role` is what a member is. `covers` names the roles that member can pivot into, and the harness does not read it yet. Any member of staff can be named as a lead. Planning selects the `foreman` role, polished work selects `qa`, and sensitive work selects `security`. Custom rosters can use different profile ids. Missing required roles become validation errors.

## Talking

- On the boss's line, `:agent <id>` puts that member's thread on the desk.
- In a swarm nobody talks. The harness routes the card, the diff, and the verdict, and a contractor never sees another agent.
- Work meant for another member goes through Chuma, or through a unit whose lead is that member.

## What everyone owes

- **Bounded context.** Read your card, named pieces, and required result manifests. Request missing context through `question` with a default. Never pull another worker's whole history.
- **Jev.** One atomic question at a time, combined in code. A coin flip goes to the boss as a trade-off, never a verdict. Security and money still require direct verification.
- **The ratchet.** Run `sweatshop memory ratchet` when improving a repeated process. Three observations produce proposals only. Ji-woo measures, Chuma prices, the boss approves.
- **Memory.** Clean closeout rolls deterministic memory automatically. Review `debrief.json` before filing a durable piece with shift provenance. Use the shelf's `memory/` maps for schema, retrieval, promotion, and privacy specifics.
- **One line of friction.** A contractor ends a unit with one `NOTES:` line when a step could have been a script or the card left it guessing. A lead quotes it when it matters.
- **Evidence.** Use exact check commands and outputs. Mark `DECISION:`, `DONE:`, `TODO:`, and `NEXT:` lines when they belong in the digest. Keep candidates separate from accepted knowledge.
- **The writing.** No em-dashes and no stock phrasing in anything the boss reads. A risk is one line.
- **The secrets.** Keys live in `~/.config/llm/api-keys.env`. They never move. Not into a log, a shift file, a piece, or a Jev state.
