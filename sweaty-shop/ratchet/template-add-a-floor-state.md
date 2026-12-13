---
name: template-add-a-floor-state
description: Every step of adding a state to the Shop Floor, with its check. The first unit template, written the day the asking state was added by hand.
status: proposed
filed: 2026-12-12
kind: template
check: cargo test -p sweatshop-tui
---

# Template, Add a State to the Shop Floor

## Outcome

A worker in the new state shows its own word and its own color on the Shop Floor, the Catwalk, and Micromanage, sorts where it belongs, and never touches the boss while he types.

## The blanks

- The state's name, one word, under ten characters. The state column is ten wide.
- Why it happens, and which event sets it.
- Whether the run has ended. That one answer decides half the steps.

## The steps

1. Add the variant to `AgentState` in `model.rs`, with its word, its rank, and whether it animates.
2. If the run has not ended, add the state to `working()`. Every check for "is it still running" reads that function and not the variant.
3. Add a color token to all three theme files under `config/themes/`, and to the `slots!` list in `theme.rs`. A state never borrows another state's color.
4. Give it a color in `state_color` and in `state_word_color`, in `views.rs`. If it needs its own motion, write the function beside `wave`.
5. Handle the event in `reduce`, in `model.rs`, and add it to the storm in `model_tests.rs`. The storm is the proof of the first invariant.
6. If the state shows a block in the thread, add the variant to `Block` and to every match on it.

## The check

`cargo test -p sweatshop-tui`, and four tests of its own.

- The row carries the word, and sorts where it should.
- The block shows on the desk, and the draft is untouched while the boss is in INSERT.
- The color is no other state's, in all three themes.
- With `reduce_motion` on, the word keeps its color and nothing moves.

## What it learned, the first time

The second step was the one that mattered. Six places in the TUI asked "is this running" by comparing against one variant. A new state that is still working would have let the boss send a second message into it, or quit over it, if each had been left alone.
