# Backends and render tests

Read this only when selecting a backend, changing crate features, or adding render tests.

## Backend selection

Ratatui 0.30 supports Crossterm, Termion, and Termwiz integrations. Crossterm is the default and the standard `DefaultTerminal` alias uses `CrosstermBackend<Stdout>`. Match the versions and features already locked by the application.

```toml
ratatui = { version = "0.30", features = ["crossterm"] }
```

For a manually constructed default backend:

```rust
use ratatui::{backend::CrosstermBackend, Terminal};

let backend = CrosstermBackend::new(std::io::stdout());
let mut terminal = Terminal::new(backend)?;
```

Prefer `ratatui::run` or `try_init` for standard full-screen applications. Manual construction is for custom writers, backend choices, viewport behavior, or lifecycle requirements. If enabling raw mode and alternate screen manually, every enabled mode needs corresponding cleanup on success and error paths.

The 0.30 workspace also publishes separate backend crates, such as `ratatui-crossterm`. Do not add these to an application already using the main crate's backend feature without checking feature and version compatibility.

Backend choice does not itself make blocking event calls asynchronous. Async behavior depends on the event integration and application loop. Likewise, RGB/underline capabilities require terminal policy beyond backend selection.

## TestBackend

`TestBackend` renders into an in-memory buffer for deterministic assertions:

```rust
use ratatui::{backend::TestBackend, Terminal};

let backend = TestBackend::new(80, 24);
let mut terminal = Terminal::new(backend)?;
terminal.draw(|frame| {
    frame.render_widget("Hello", frame.area());
})?;

let buffer = terminal.backend().buffer();
assert_eq!(buffer[(0, 0)].symbol(), "H");
# Ok::<(), std::io::Error>(())
```

Use it for:

- Exact cells, styles, borders, and popup clearing.
- Narrow, ordinary, and wide dimensions.
- Empty areas, clipping, and resize boundaries.
- Selection/highlight state and text wrapping.

A buffer snapshot cannot exercise raw mode, alternate-screen transitions, keyboard protocols, actual terminal Unicode behavior, or restoration after exit. Pair deterministic tests with at least one isolated pseudo-terminal scenario for those behaviors.

Official API: <https://docs.rs/ratatui/0.30.2/ratatui/backend/index.html> and <https://docs.rs/ratatui/0.30.2/ratatui/backend/struct.TestBackend.html>.
