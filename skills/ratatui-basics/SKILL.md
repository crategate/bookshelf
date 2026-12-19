---
name: ratatui-basics
description: Use for Ratatui application structure, event loops, terminal initialization and restoration, drawing, backends, and TestBackend verification.
---

# Ratatui Basics

API baseline: Ratatui 0.30, checked against 0.30.2 crate sources on 2026-12-13. Match the application's existing backend and architecture.

Ratatui renders each frame into a buffer and the terminal diffs current and previous buffers. Keep domain state and effects outside rendering. Event input comes from the backend's event library, not Ratatui itself.

## Choose terminal ownership

- `ratatui::run(|terminal| ...)` owns standard setup and restoration around a closure.
- `ratatui::try_init()` / `try_restore()` expose errors; `init()` / `restore()` are the panic/print variants.
- `init_with_options` supports custom viewports. Construct `Terminal` manually for custom backends or lifecycle needs.
- The standard helpers enable raw mode and, except custom viewport options, the alternate screen. They install a panic hook. Applications enabling mouse capture, bracketed paste, or keyboard enhancement must restore those too.

```rust
fn main() -> std::io::Result<()> {
    ratatui::run(|terminal| {
        loop {
            terminal.draw(|frame| {
                frame.render_widget("Hello, world!", frame.area());
            })?;
            if crossterm::event::read()?.is_key_press() {
                break Ok(());
            }
        }
    })
}
```

Read [app-structure.md](references/app-structure.md) when changing the event loop, state ownership, or custom terminal lifecycle. Read [backends.md](references/backends.md) only for backend selection, feature flags, or `TestBackend`.

## Event and drawing rules

- Use one input owner. With Crossterm, do not combine `EventStream` with competing `poll`/`read` calls.
- Handle `KeyEventKind::Press` deliberately; ignore releases and decide whether repeats are meaningful.
- Draw after relevant state changes, resize events, or an active animation deadline. An idle event-driven app need not redraw continuously.
- `terminal.draw` returns a `CompletedFrame`; `Frame` is valid only during its draw closure.
- `frame.area()` is the drawable `Rect`; `frame.buffer_mut()` exposes the current buffer for advanced rendering.
- Render functions should not perform blocking I/O or mutate domain state. Keep request identity and cancellation in the update/effect layer.

For broader terminal restoration, input ownership, and PTY verification policy, use the separate `tui-design` skill. [Provenance](../ratatui/references/provenance.md).
