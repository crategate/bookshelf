# Flex modes

Read this when aligning fixed-size elements or distributing surplus space. `Flex` does not replace constraints; it controls placement after sizing.

| Mode | Placement |
|---|---|
| `Start` | Content at the start; surplus at the end |
| `End` | Content at the end; surplus at the start |
| `Center` | Surplus on both sides |
| `SpaceBetween` | Surplus between elements, none at edges |
| `SpaceAround` | Space around elements; half-size edge gaps |
| `SpaceEvenly` | Equal gaps including edges |
| `Legacy` | Historical behavior; use only for compatibility |

```rust
use ratatui::layout::{Constraint, Flex, Layout};

let areas = Layout::horizontal([
    Constraint::Length(10),
    Constraint::Length(10),
])
.flex(Flex::SpaceBetween)
.spacing(2)
.areas(area);
```

`Start` is the default modern alignment. `SpaceBetween` suits navigation or actions spread across a bar. `Center` suits a fixed-size group; if surrounding flexible regions are themselves meaningful elements, use `Fill(1)` around the centered element instead.

Margins reduce the input area before splitting. Spacing reserves gaps between segments. Test their interaction at narrow sizes: requested margins, gaps, and fixed elements can exceed available cells.

```rust
let [_, center, _] = Layout::vertical([
    Constraint::Fill(1),
    Constraint::Length(height),
    Constraint::Fill(1),
]).areas(area);

let [_, center, _] = Layout::horizontal([
    Constraint::Fill(1),
    Constraint::Length(width),
    Constraint::Fill(1),
]).areas(center);
```

This nested pattern centers a fixed rectangle. It does not clamp `width` or `height`; decide the small-terminal behavior explicitly.

Official API: <https://docs.rs/ratatui/0.30.2/ratatui/layout/enum.Flex.html>.
