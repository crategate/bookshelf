# Custom widgets

Read this when implementing `Widget`/`StatefulWidget` or writing cells directly.

## Reusable stateless widget

```rust
use ratatui::{buffer::Buffer, layout::Rect, text::Line, widgets::Widget};

struct Counter {
    value: u32,
    label: String,
}

impl Widget for &Counter {
    fn render(self, area: Rect, buf: &mut Buffer) {
        Line::raw(format!("{}: {}", self.label, self.value)).render(area, buf);
    }
}
```

`Widget::render` consumes `self`; implementing for `&Counter` leaves the counter reusable. A consuming implementation can delegate to `(&self).render(area, buf)` when both forms are useful.

## External state

```rust
impl StatefulWidget for &ScrollableList {
    type State = ScrollableListState;

    fn render(self, area: Rect, buf: &mut Buffer, state: &mut Self::State) {
        for (row, item) in self.items.iter()
            .skip(state.offset)
            .take(area.height as usize)
            .enumerate()
        {
            let index = state.offset + row;
            let style = if Some(index) == state.selected {
                Style::new().reversed()
            } else {
                Style::default()
            };
            buf.set_string(area.x, area.y + row as u16, item, style);
        }
    }
}
```

Keep selection and offset valid when items or the viewport change. For wide/combining text or long strings, use Ratatui text widgets or Unicode-aware truncation instead of assuming one byte per cell.

## Composition

```rust
impl Widget for &Panel {
    fn render(self, area: Rect, buf: &mut Buffer) {
        let block = Block::bordered().title(self.title.as_str());
        let inner = block.inner(area);
        block.render(area, buf);
        Paragraph::new(self.content.as_str()).render(inner, buf);
    }
}
```

Compute `inner` before consuming the block. Composition inherits clipping and text behavior from existing widgets and is usually safer than manual cell loops.

## Buffer operations

- `buf[(x, y)]` accesses a cell; `set_char` and `set_style` modify it.
- `buf.set_string(x, y, text, style)` writes a string with a maximum width variant available.
- `buf.set_line(x, y, &line, width)` writes styled spans.
- `buf.set_style(area, style)` applies a style to a rectangle.

Check empty rectangles and boundaries before arithmetic. Indexing outside the buffer can panic; writing outside the logical widget area can corrupt neighboring content. Avoid `area.x + area.width` overflow patterns on untrusted dimensions.

Do not use `label.len()` to center terminal text: bytes are not terminal cells. Use `Line::width` or the application's Unicode width helper. Keep rendering deterministic; advance animation frames in the update loop rather than a mutable widget's `render`.

## Checks

Render the same widget twice when using a reference implementation. Test zero width/height, exact-fit content, overflow content, wide/combining text, selection at list boundaries, and styles at every affected cell.

Official traits: <https://docs.rs/ratatui/0.30.2/ratatui/widgets/trait.Widget.html> and <https://docs.rs/ratatui/0.30.2/ratatui/widgets/trait.StatefulWidget.html>.
