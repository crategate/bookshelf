# Text, selection, and scrolling widgets

## Block and Paragraph

```rust
use ratatui::widgets::{Block, Borders, Padding, Paragraph, Wrap};

let block = Block::new()
    .borders(Borders::ALL)
    .title("Title")
    .title_bottom("Footer")
    .padding(Padding::horizontal(1));
let inner = block.inner(area);

let paragraph = Paragraph::new(text)
    .block(block)
    .wrap(Wrap { trim: true })
    .scroll((offset_y, offset_x));
```

`Block::bordered()` is the concise bordered form. A block decorates/containers content; attach it to a content widget or render it and then render content into `inner`. `Paragraph` accepts text-like values, including styled `Text` and lines.

`Wrap { trim: true }` trims leading whitespace when wrapping; choose according to whether indentation is meaningful. Scroll offsets are `(vertical, horizontal)`. Test wrapped height separately from source line count.

## List

```rust
use ratatui::widgets::{Block, List, ListItem, ListState};

let items = data.iter().map(|item| ListItem::new(item.as_str())).collect::<Vec<_>>();
let list = List::new(items)
    .block(Block::bordered().title("Items"))
    .highlight_style(Style::new().reversed())
    .highlight_symbol("> ")
    .repeat_highlight_symbol(true);
let mut state = ListState::default();
state.select(Some(0));
frame.render_stateful_widget(list, area, &mut state);
```

Selection is `Option<usize>`. Guard modulo arithmetic when `data` is empty. After filtering/deletion, choose a valid selection and scroll offset rather than relying on the old index.

`ListDirection` controls top-to-bottom or bottom-to-top layout. Multi-line items make selected-row offset calculations different from simple item counts; test those explicitly.

## Table

```rust
use ratatui::layout::Constraint;
use ratatui::widgets::{Cell, Row, Table, TableState};

let rows = data.iter().map(|row| Row::new(vec![
    Cell::from(row.name.as_str()),
    Cell::from(row.value.as_str()),
]));
let table = Table::new(rows, [Constraint::Length(15), Constraint::Fill(1)])
    .header(Row::new(vec!["Name", "Value"]).bottom_margin(1))
    .highlight_style(Style::new().reversed())
    .highlight_symbol("> ");
let mut state = TableState::default();
state.select(Some(0));
frame.render_stateful_widget(table, area, &mut state);
```

Pass widths at construction or through the supported builder API. Column constraints follow layout semantics. Selection and column/row scrolling are external state concerns; inspect `TableState` methods before implementing custom navigation.

## Tabs

```rust
let tabs = Tabs::new(titles)
    .select(selected)
    .highlight_style(Style::new().bold())
    .divider(" | ");
```

Keep `selected` within the title count. Tab selection is a value on the widget, unlike `ListState` and `TableState`.

## Scrollbar

```rust
use ratatui::widgets::{Scrollbar, ScrollbarOrientation, ScrollbarState};

let scrollbar = Scrollbar::new(ScrollbarOrientation::VerticalRight)
    .begin_symbol(Some("↑"))
    .end_symbol(Some("↓"))
    .thumb_symbol("█")
    .track_symbol(Some("│"));
let mut state = ScrollbarState::new(content_length)
    .position(position)
    .viewport_content_length(viewport_length);
frame.render_stateful_widget(scrollbar, scrollbar_area, &mut state);
```

Define what content length means for the wrapped/virtualized view. Keep position and viewport length in the same units. Render the scrollbar in its intended track area, usually beside rather than over content.

Official widget docs: <https://docs.rs/ratatui/0.30.2/ratatui/widgets/index.html>.
