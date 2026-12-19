---
name: ratatui-widgets
description: Use for Ratatui built-in widgets, Widget and StatefulWidget implementations, selection and scroll state, popups, and direct Buffer rendering.
---

# Ratatui Widgets

API baseline: Ratatui 0.30, checked against 0.30.2 crate sources on 2026-12-13.

## Rendering contracts

- `Widget::render(self, area, buf)` consumes the widget value. Implement `Widget for &MyWidget` when the same value should render repeatedly.
- `StatefulWidget` adds an associated `State` and receives `&mut State`; use `frame.render_stateful_widget(widget, area, &mut state)`.
- Render only inside the supplied `Rect`, including empty areas. Compose existing widgets before writing cells directly.
- `WidgetRef` is not part of this 0.30 API baseline; use a reference implementation of `Widget`.

```rust
use ratatui::{buffer::Buffer, layout::Rect, text::Line, widgets::Widget};

impl Widget for &Status {
    fn render(self, area: Rect, buf: &mut Buffer) {
        Line::raw(self.text.as_str()).render(area, buf);
    }
}
```

Read [custom-widgets.md](references/custom-widgets.md) when implementing traits, composing a block with inner content, or using `Buffer` directly.

## Built-in selection

| Widget | Purpose | External state |
|---|---|---|
| `Block` | Borders, titles, padding around content | None |
| `Paragraph` | Styled text, wrapping, scrolling | None |
| `List` | Selectable items | `ListState` |
| `Table` | Rows and constrained columns | `TableState` |
| `Tabs` | Tab labels and selected index | None |
| `Scrollbar` | Position and viewport indicator | `ScrollbarState` |
| `Gauge` / `LineGauge` | Full-row / thin progress | None |
| `Sparkline`, `Chart`, `BarChart`, `Canvas` | Data visualization | None |
| `Clear` | Erase an overlay's underlying cells | None |

Read [text-and-selection.md](references/text-and-selection.md) for `Block`, `Paragraph`, `List`, `Table`, `Tabs`, and scroll state. Read [visualization-and-overlays.md](references/visualization-and-overlays.md) only for progress, charts, canvas, or popup erasure.

## Correctness checks

- `ListState::select(Option<usize>)` and `TableState::select` control selection; `None` means no selection. Keep selection valid after filtering or deletion.
- Build rows/items from the visible data snapshot, not stale indices. Virtualize long data when render cost matters.
- `Paragraph::wrap(Wrap { trim })` controls wrapping; `.scroll((y, x))` offsets rows and columns. Test wide and combining user text.
- Compute `block.inner(area)` before rendering the block, then render content in the inner area.
- Render `Clear` in the popup rectangle before its content. Verify popup boundaries at small sizes.
- Avoid mutating animation or application state from `render`; update it in the event loop so tests and redraws stay deterministic.

[Provenance](../ratatui/references/provenance.md).
