# Constraints

Read this when choosing or debugging layout constraints.

## Semantics

- `Length(n)` requests n cells.
- `Min(n)` and `Max(n)` request lower and upper bounds.
- `Percentage(n)` and `Ratio(a, b)` are relative to the entire area being divided.
- `Fill(weight)` distributes excess space proportionally among fill elements.

Priority is `Min`, then `Max`, then `Length`, `Percentage`, `Ratio`, and finally `Fill`. This ordering describes solver preferences, not guaranteed sizes under impossible constraints.

`Constraint` in Ratatui 0.30.2 does not provide chaining methods such as `Min(20).max(40)`. Use separate elements/constraints or choose a layout that expresses the actual bounds.

## Fixed and flexible regions

```rust
let [header, body, footer] = Layout::vertical([
    Constraint::Length(3),
    Constraint::Fill(1),
    Constraint::Length(1),
]).areas(area);
```

```rust
let [left, middle, right] = Layout::horizontal([
    Constraint::Fill(1),
    Constraint::Fill(2),
    Constraint::Fill(1),
]).areas(area);
```

For equal columns, either `[Constraint::Fill(1); 3]` or three `Ratio(1, 3)` values works. `Fill` expresses sharing excess space; ratios express fractions of the input area.

## Mixed constraints

```rust
let [fixed, flexible, quarter] = Layout::horizontal([
    Constraint::Length(20),
    Constraint::Fill(1),
    Constraint::Percentage(25),
]).areas(area);
```

The percentage is based on the original area, not the space left after the 20-cell region. Complex mixtures can have non-obvious solutions. Prefer a nested layout when the intent is “fixed sidebar, then divide what remains.”

## Dynamic counts

```rust
fn columns(count: usize, area: Rect) -> Vec<Rect> {
    let constraints = vec![Constraint::Fill(1); count];
    Layout::horizontal(constraints).split(area).to_vec()
}
```

Use `areas` for a compile-time count and `split` otherwise. `areas` panics on a count mismatch; `try_areas` returns `TryFromSliceError`.

## Collection helpers

Ratatui 0.30 provides `Constraint::from_lengths`, `from_ratios`, `from_percentages`, `from_maxes`, `from_mins`, and `from_fills` for iterators. These construct constraint collections; they do not alter solver priority.

## Verification

Test the exact constraints at realistic minimum and maximum dimensions. Assert all returned rectangles, including empty ones, rather than checking only that rendering avoids a panic. Check content separately: a mathematically valid `Rect` can still clip essential controls.

Official API: <https://docs.rs/ratatui/0.30.2/ratatui/layout/enum.Constraint.html>.
