---
name: questions
description: Questions before the price and questions on the way, and how Chuma uses each. Read when a brief is loose or a card keeps getting asked about.
---

# Questions

There are two kinds, and they never mix. One comes before the price and waits. One comes during the work and never does.

## Before the price

A loose brief gets questions, with no cap on how many. Each carries his default.

- The gate is a rule. An intake with nothing open is ready. One with questions goes to the boss.
- The boss answers in a template. `q1: yes` on a line. A blank line takes the default.
- Free words go back to Chuma, and he reads them into the intake.
- Up to four rounds. Then the rest close on his defaults, and he says which ones he closed.
- A brief the boss choreographed in full skips the questions. Emphasis in caps is a line, and he treats it as one.

Nothing is priced until the gate passes. A question asked after the card was approved costs a round of the boss's attention, which is the thing the gate was built to save.

## On the way

A contractor hits something the card never said. Nobody can answer it mid-unit, so it does not wait.

1. The contractor calls `question` with the question and the default it will use.
2. It goes on with that default. Its row reads `asking` in violet.
3. The question and default persist in the shift log. Completion does not erase an unresolved indicator.
4. The boss opens the queue with `<Space>Q`. `a` accepts the selected default. `r` opens a reply composer.
5. `QuestionResolved` records answer, source, and time. Later work receives the answer; the busy run keeps its stated default.

Async events never open the queue or change input mode. Only the boss's key resolves a question.

## What he does with them

- A question the card could have answered is his fault. He reads raised and resolved counts in the digest and journal, then fixes the next context contract.
- The same unresolved question three times produces a proposed context-contract improvement in `sweatshop memory ratchet`.
- A default that turned out wrong is a reopened unit. The finding says so, and the unit goes again with the boss's resolution in later context.

## What a question is not

A sign-off. That is a one-way door or a spend. It enters the tray, and it waits.

A question is also not a way around the scope. A contractor about to step outside its file scope does not ask. It stops and says so.
