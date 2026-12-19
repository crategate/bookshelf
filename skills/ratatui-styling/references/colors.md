# Colors and modifiers

Read this for exact color variants, compatibility, and feature-dependent behavior.

## Color variants

Ratatui 0.30.2 defines:

- `Reset`, `Black`, `Red`, `Green`, `Yellow`, `Blue`, `Magenta`, `Cyan`.
- `Gray` (ANSI white), `DarkGray` (bright black), and `White` (bright white).
- `LightRed`, `LightGreen`, `LightYellow`, `LightBlue`, `LightMagenta`, `LightCyan`.
- `Rgb(u8, u8, u8)` and `Indexed(u8)`.

There are no `LightBlack`, `LightWhite`, or `LightGray` enum variants. String parsing accepts aliases such as `light-black` for `DarkGray` and `bright-white` for `White`; parsing aliases are not enum names.

```rust
use ratatui::style::{Color, Style};

let foreground = Style::new().fg(Color::LightBlue);
let indexed = Style::new().fg(Color::Indexed(208));
let rgb = Style::new().fg(Color::Rgb(255, 128, 0));
let converted = Color::from_u32(0xFF7F50);
```

## Indexed palette

Indexes 0–15 are terminal-defined standard/bright colors. Indexes 16–231 form a 6×6×6 color cube; 232–255 form a grayscale ramp. Users can remap portions of their terminal palette, so an index is not a universal exact color.

## Compatibility

Basic named colors are the most portable. Indexed and RGB output depend on terminal capability and backend behavior. Crossterm does not automatically choose a safe fallback for every unsupported terminal. Follow application settings such as `NO_COLOR` before capability detection and test the actual terminal path.

Do not claim formal contrast/accessibility compliance from ANSI names or RGB values alone. Pair semantic colors with text or shape and keep labels legible with color disabled.

## Modifiers

`Modifier` bitflags include `BOLD`, `DIM`, `ITALIC`, `UNDERLINED`, `SLOW_BLINK`, `RAPID_BLINK`, `REVERSED`, `HIDDEN`, and `CROSSED_OUT`.

```rust
let style = Style::new()
    .add_modifier(Modifier::BOLD | Modifier::UNDERLINED)
    .remove_modifier(Modifier::DIM);
```

Blinking and hidden text are poor choices for essential state. Modifier rendering varies by terminal; preserve meaning without them.

## Stylize shorthand

`Stylize` provides foreground names (`red`, `light_red`, `gray`, etc.), background names (`on_red`, `on_light_blue`), and modifiers (`bold`, `dim`, `italic`, `underlined`, `reversed`). It is implemented for strings and styled types. Import `ratatui::style::Stylize` explicitly when not using a prelude that includes it.

## Optional features

- Underline color depends on the crate's underline-color feature and backend support.
- Palette conversion is available with the `palette` feature.
- Serde support uses string representations in current Ratatui, including `#RRGGBB` and indexed strings. Do not copy old enum-map serialization examples into new formats.

Official API: <https://docs.rs/ratatui/0.30.2/ratatui/style/enum.Color.html> and <https://docs.rs/ratatui/0.30.2/ratatui/style/struct.Modifier.html>.
