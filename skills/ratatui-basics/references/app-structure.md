# Application structure and events

Use this reference when changing the main loop or terminal ownership. The simple `ratatui::run` example in `SKILL.md` is sufficient for a basic blocking application.

## Explicit restoration

```rust
fn main() -> std::io::Result<()> {
    let mut terminal = ratatui::try_init()?;
    let result = run(&mut terminal);
    let restore_result = ratatui::try_restore();
    match (result, restore_result) {
        (Err(error), _) => Err(error),
        (Ok(()), result) => result,
    }
}

fn run(terminal: &mut ratatui::DefaultTerminal) -> std::io::Result<()> {
    loop {
        terminal.draw(render)?;
        if should_quit()? {
            return Ok(());
        }
    }
}
# fn render(_: &mut ratatui::Frame) {}
# fn should_quit() -> std::io::Result<bool> { Ok(true) }
```

Keep the loop in a separate function so every normal/error return reaches restoration. `try_init` and `try_restore` return errors; `init` panics on setup failure and `restore` prints cleanup errors. Choose deliberately.

## State and effects

A reusable application usually separates:

1. Input or task completion becomes an event.
2. Update applies the event to state and returns effects.
3. Effects perform I/O outside drawing and later produce completion events.
4. Draw renders a state snapshot.

For an app-as-widget design, implement `Widget for &App` and compose child widgets. This makes the rendering boundary explicit without moving event handling into the widget.

```rust
terminal.draw(|frame| {
    frame.render_widget(&app, frame.area());
})?;
```

Do not start network requests, scan files, or advance animation state inside `render`. Trigger those from updates and use deadlines or completion events for later frames.

## Crossterm events

A blocking loop can match `event::read()`:

```rust
use crossterm::event::{self, Event, KeyCode, KeyEventKind};

match event::read()? {
    Event::Key(key) if key.kind == KeyEventKind::Press => {
        if key.code == KeyCode::Char('q') {
            // request quit
        }
    }
    Event::Resize(_, _) => {
        // next draw uses the new terminal size
    }
    _ => {}
}
```

For asynchronous or multi-source work, use one `EventStream` merged with task completions and optional animation deadlines. Do not add `poll`/`read` calls elsewhere. Blocking `event::poll(Duration)` is appropriate only when no competing reader exists and the timeout represents a real redraw deadline.

Handle resize by rendering the new `frame.area()`; do not cache terminal dimensions as authoritative state. Treat key release separately from press. Bracketed paste and enhanced keyboard modes require explicit setup and cleanup.

## Useful terminal/frame calls

| Call | Purpose |
|---|---|
| `terminal.draw(f)` | Render and flush a frame |
| `terminal.clear()` | Clear the viewport and buffers when a full reset is required |
| `terminal.size()` | Query terminal size |
| `terminal.insert_before(n, f)` | Insert lines before an inline viewport |
| `frame.area()` | Current drawable rectangle |
| `frame.render_widget(w, area)` | Render stateless content |
| `frame.render_stateful_widget(w, area, state)` | Render with external state |
| `frame.set_cursor_position(pos)` | Place a visible cursor |
| `frame.buffer_mut()` | Access the frame buffer |

Check the 0.30.2 `ratatui::init` module documentation before replacing an existing custom lifecycle: scoped guards can cover modes beyond the standard helpers.
