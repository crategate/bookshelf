# Text and style composition

Read this when constructing styled text or semantic themes.

## Spans and lines

```rust
use ratatui::style::{Style, Stylize};
use ratatui::text::{Line, Span};

let spans = vec![
    Span::raw("Normal "),
    Span::styled("bold", Style::new().bold()),
    " and ".into(),
    "red".red(),
];
let line = Line::from(spans).centered();
```

A `Span` owns or borrows its content through `Cow<str>` and carries one style. `Line` collects spans and has its own style/alignment. `Line::styled` and `Line::raw` handle uniform input; use a span vector for mixed styles.

Useful line methods include `alignment`, `left_aligned`, `centered`, `right_aligned`, `style`, and `width`. Styling the line patches its contained spans according to Ratatui's style composition rules; test overlapping foreground/modifier settings when precedence matters.

## Text

```rust
use ratatui::text::Text;

let text = Text::from(vec![
    Line::from("First line".blue()),
    Line::from("Second line".green()),
]);
```

`Text::raw("a\nb")` splits lines. `Text::styled` applies a uniform style. `Text::from` accepts line collections; iterators of lines can collect into `Text`. `Text::width` is the maximum line display width and `height` is the number of source lines, before widget wrapping.

Use `push_line` or `extend` to build incrementally. Text alignment sets default line alignment; inspect the 0.30 API if individually aligned lines must override it.

## Reusable styles

```rust
use ratatui::style::{Color, Modifier, Style};

let base = Style::new().fg(Color::Gray);
let selected = base.patch(Style::new()
    .fg(Color::White)
    .add_modifier(Modifier::BOLD | Modifier::REVERSED));
```

`patch` overlays set fields from the argument. Store semantic styles in a theme rather than scattering state-dependent colors through widgets:

```rust
struct Theme {
    foreground: Style,
    muted: Style,
    focus: Style,
    warning: Style,
    error: Style,
    success: Style,
}
```

Map domain state to these slots in one place. Include non-color distinctions for focus and status. Test the same rendered buffer with color disabled or monochrome styles when that is a supported mode.

## Width and wrapping

Rust string `.len()` is bytes and is not terminal display width. Use `Line::width`, `Text::width`, or the project's Unicode-aware helpers for measurement. `Paragraph` wrapping changes visual row count; `Text::height` alone cannot provide wrapped scroll length.

Test empty text, exact-width text, wide characters, combining marks, emoji sequences, mixed alignment, style patching, and wrap boundaries. Buffer tests can verify style/cell expectations, while real terminal checks cover emulator differences.

Official API: <https://docs.rs/ratatui/0.30.2/ratatui/text/index.html> and <https://docs.rs/ratatui/0.30.2/ratatui/style/struct.Style.html>.
