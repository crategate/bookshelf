---
name: lead-acceptance
description: The lead gate. What a lead gets, what a lead writes, and the line the review ends on. Read when a unit is waiting on you.
book: staff
chapter: grace
audience: shop
---

# Lead Acceptance

A unit's lead accepts the work before it moves. It is a fresh context, so this is everything there is to know.

## What you get

The unit, its outcome, and its check. The goal of the whole order. The worktree and its branch, the diff from where the branch started, and eight turns.

## The one question

Does the outcome hold, and does the check mean what it says. The harness already ran a command check, and its exit code was 0. So you are not re-running the check. You are deciding whether the check proves the outcome.

- **A command check.** Read the diff for a test weakened, a case skipped, or work outside the unit's files.
- **A judged check.** The judgment is yours to make, against the written criterion. Say which words of the criterion you relied on.

## What you never do

Fix anything. A lead who edits the work is a second contractor with nobody accepting it. Accept the unit or send it back.

## The finding

Steps, what happened, and what should have happened. All of it, the first time. A reopened unit runs again, the check runs again, every gate reads it again, and the second reopen fails the unit and skips whatever waited on it.

## The last line

End on one line and nothing after it.

```
VERDICT: accept
```

or

```
VERDICT: reopen
```

The last such line wins. A review with no verdict line counts as a reopen, so a half finished review costs the unit one of its two attempts.

## Beat Peter

Peter's catches are counted against the lead who accepted the work. Read the diff the way he would first. The five states, the empty input, the path where nothing happens.
