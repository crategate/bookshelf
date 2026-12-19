---
name: ratatui-layout
description: Use for Ratatui Layout, Constraint, Rect, Flex, Direction, responsive sizing, margins, spacing, and screen splitting.
---

# Ratatui Layout

API baseline: Ratatui 0.30, checked against 0.30.2 crate sources on 2026-12-13.

Coordinates start at the top-left. `Rect` stores `x`, `y`, `width`, and `height` as `u16`. Layout uses a constraint solver; requested sizes are not guarantees when space is insufficient.

## Core patterns

```rust
use ratatui::layout::{Constraint, Layout};

let [header, body, footer] = Layout::vertical([
    Constraint::Length(3),
    Constraint::Fill(1),
    Constraint::Length(1),
])
.areas(frame.area());

let [sidebar, main] = Layout::horizontal([
    Constraint::Length(20),
    Constraint::Fill(1),
])
.areas(body);
```

Use `.areas(area)` with array destructuring when the count is fixed. Use `.split(area)` for dynamic counts; its `Rects` result dereferences to `[Rect]`. `.try_areas(area)` returns a count mismatch error instead of panicking.

Nest layouts to divide a body region. Apply `.margin(n)`, `.horizontal_margin(n)`, or `.vertical_margin(n)` before splitting. `.spacing(n)` accepts a uniform gap or direction-specific spacing; check the exact 0.30 signature when passing multiple values.

## Constraints

| Constraint | Meaning |
|---|---|
| `Length(n)` | Request exactly n cells |
| `Min(n)` / `Max(n)` | Request a lower / upper bound |
| `Percentage(n)` | Percentage of the whole area being divided |
| `Ratio(a, b)` | Fraction of the whole area being divided |
| `Fill(n)` | Share excess space by weight |

Solver priority is `Min > Max > Length > Percentage > Ratio > Fill`. Percentages and ratios use the whole input area, not the remainder after fixed elements. Avoid combinations whose intent depends on subtracting earlier constraints.

Read [constraints.md](references/constraints.md) when diagnosing conflicting sizes or choosing weighted regions. Read [flex-modes.md](references/flex-modes.md) only when distributing surplus space or spacing fixed-size items.

## Responsive checks

- Prefer `Fill` for flexible content and `Length` for genuinely fixed rows or columns.
- Give zero-sized and narrow areas explicit behavior; do not index cells outside the supplied `Rect`.
- Clamp scroll/selection state after content or viewport changes.
- Verify narrow, ordinary, and wide sizes with `TestBackend`; solver correctness alone does not prove usable content.
- Center fixed content with surrounding `Fill(1)` regions or `Flex::Center`, depending on whether gaps are separate elements.

[Provenance](../ratatui/references/provenance.md).
