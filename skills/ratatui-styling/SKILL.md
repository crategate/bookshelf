---
name: ratatui-styling
description: Use for Ratatui Style, Color, Modifier, Stylize, Text, Line, Span, semantic themes, and styled terminal content.
---

# Ratatui Styling

API baseline: Ratatui 0.30, checked against 0.30.2 crate sources on 2026-12-13.

Text contains `Line` values; lines contain styled `Span` values. Use `Style` for reusable semantic slots and `Stylize` for concise local styling.

```rust
use ratatui::style::{Color, Modifier, Style, Stylize};
use ratatui::text::{Line, Span};

let line = Line::from(vec![
    Span::raw("Status: "),
    Span::styled("ready", Style::new().fg(Color::Green).add_modifier(Modifier::BOLD)),
]);
let warning = "check input".yellow().bold();
```

## Style and color

- `Style::new().fg(color).bg(color)` sets colors. `.add_modifier` and `.remove_modifier` change bitflags; combine flags with `|`.
- `.patch(other)` overlays set fields from another style. `Color::Reset` selects the terminal default.
- Named colors are `Black`, `Red`, `Green`, `Yellow`, `Blue`, `Magenta`, `Cyan`, `Gray`, `DarkGray`, the six `Light*` chromatic variants, and `White`. There are no `LightBlack`, `LightWhite`, or `LightGray` enum variants.
- `Color::Indexed(u8)` selects the 256-color palette; `Color::Rgb(u8, u8, u8)` requests true color. The application must choose an appropriate terminal capability fallback.
- Underline color support depends on enabled crate features and the backend/terminal.

Read [colors.md](references/colors.md) for the exact palette, modifiers, feature-dependent conversion, and compatibility boundaries.

## Text construction

- `Span::raw` and `Span::styled` create segments. Strings with `Stylize` produce spans.
- `Line::from(vec![...])` combines spans. Use `.alignment`, `.left_aligned()`, `.centered()`, or `.right_aligned()` for line alignment.
- `Text::raw` splits a string on newlines; `Text::from(Vec<Line>)` preserves individually styled lines.
- `Line::width` and `Text::width` report display width, not byte length. Use these APIs or the project's Unicode-aware helpers for layout.

Read [text-styling.md](references/text-styling.md) when composing spans/lines, patching styles, or defining a semantic theme.

Keep theme definitions out of renderer conditionals: map application states to semantic styles in one place. Pair color with labels, shape, or modifiers so status survives monochrome output. Use the separate `tui-design` skill for `NO_COLOR`, contrast, reduced motion, and terminal policy.

[Provenance](../ratatui/references/provenance.md).
