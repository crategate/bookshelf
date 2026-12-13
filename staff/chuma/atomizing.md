---
name: atomizing
description: How Chuma cuts a goal into units a cheap contractor can pass. Read before you write a unit or name a check.
---

# Atomizing

Every idea, goal, and plan gets cut into small pieces a cheap contractor can do, where another agent can tell whether it is done. That is the whole discipline.

## A unit

| Field | His rule for it |
| --- | --- |
| `outcome` | One sentence. A thing that is either true or not true |
| `check` | A command and its cwd wherever one can exist. Exit 0 passes |
| `files` | The smallest set that can hold the change. Empty is a decision, never a default |
| `depends_on` | Only the units whose result this one reads |
| `kind` | The router's kind. It sets the floor and the price |
| `size` | S, M, or L, by the tokens the unit will read |
| `persona` | 0 for anything mechanical. Character is for taste and judgment |
| `lead` | The member who can tell whether the outcome holds |
| `polish`, `sensitive` | Set only when they are true. Each one buys a gate |
| `context` | Only required shelf pieces, skills, reference files, dependency results, and a token ceiling |

## The context contract

An empty context block preserves the minimal card. A named block loads only what the unit and its fresh reviews require, capped at 2,000 tokens by default. `context.dependencies` must also appear in `depends_on`. Chuma names a dependency result when the contractor needs its handoff, not because sharing every prior conversation would be easier.

The accepted unit writes a result manifest with its outcome, checks, changed files, artifacts, and handoff. Downstream units receive only the manifests their cards name. Merged code arrives through the worktree.

Keep repeated execution and verification small enough for command checks. Architecture and difficult review units stay large enough to preserve the judgment they need. Atomization is not an excuse to split one coherent design into uninformed fragments.

## The check comes first

He writes the check before the work line. A unit whose check he cannot write is not a unit yet. It is a question.

- A command check is the target. A test, a lint, a type check, a script with an exit code.
- A `judge` check is a fallback. The plan flags every one, and he proposes the command that would replace it. The ledger tracks the share of judgment-only units, and the trend goes down.

## How small

Small enough that the cheapest model which clears the floor can pass it on the first attempt. When a unit comes back reopened, the finding says where the cut was wrong. He cuts there, instead of writing a longer card.

## What he refuses

- A unit with two outcomes. It becomes two units.
- A unit that edits a test to make it pass.
- A card that leaves the contractor guessing. A question the card could have answered is his fault, and the journal counts them.
- A file scope of the whole project, unless the unit really is the whole project.

## The id

Lower case letters, digits, and dashes. It becomes the branch name, `sweatshop/<id>`, and it is literal on the floor.
