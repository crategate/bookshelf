# Progress, visualization, and overlays

Read this only for these widget families.

## Gauge and LineGauge

```rust
let gauge = Gauge::default()
    .block(Block::bordered().title("Progress"))
    .gauge_style(Style::new().fg(Color::Green))
    .percent(75)
    .label("75%");

let line = LineGauge::default()
    .ratio(0.75)
    .filled_style(Style::new().green())
    .unfilled_style(Style::new().dark_gray());
```

`percent` accepts `u16`; `ratio` accepts `f64`. Validate or clamp untrusted values and define the unknown/indeterminate presentation rather than displaying misleading zero progress.

## Sparkline

```rust
let sparkline = Sparkline::default()
    .data(&samples)
    .max(10)
    .style(Style::new().green());
```

Keep `samples` alive for rendering. Set an explicit scale when comparisons across frames matter; automatic scaling can make identical shapes represent different values.

## Chart

```rust
let dataset = Dataset::default()
    .name("Samples")
    .marker(Marker::Braille)
    .graph_type(GraphType::Line)
    .data(&points);
let chart = Chart::new(vec![dataset])
    .x_axis(Axis::default().bounds([0.0, 4.0]).labels(vec!["0", "2", "4"]))
    .y_axis(Axis::default().bounds([0.0, 5.0]).labels(vec!["0", "2.5", "5"]));
```

Set axis bounds and labels intentionally. Braille and other markers have different terminal-cell resolution and Unicode requirements.

## BarChart

Construct `Bar` values, group them with `BarGroup`, and supply the group to `BarChart::data`. Configure `bar_width`, `bar_gap`, `bar_style`, and `value_style`. Test labels at narrow widths; values and labels need cell-space, not byte-space.

## Canvas

```rust
let canvas = Canvas::default()
    .x_bounds([0.0, 100.0])
    .y_bounds([0.0, 100.0])
    .marker(Marker::Braille)
    .paint(|ctx| {
        ctx.draw(&Rectangle { x: 10.0, y: 10.0, width: 30.0, height: 20.0, color: Color::Green });
        ctx.draw(&Circle { x: 50.0, y: 50.0, radius: 20.0, color: Color::Yellow });
    });
```

Canvas shapes live in `ratatui::widgets::canvas`. Choose bounds and marker together; canvas drawing is appropriate for shapes, not ordinary text layout.

## Clear and overlays

```rust
frame.render_widget(Clear, popup_area);
frame.render_widget(popup_content, popup_area);
```

`Clear` resets cells in the popup rectangle so lower layers do not bleed through. Render it immediately before the popup layer. Verify the popup rectangle is clipped/valid at small dimensions and that closing it redraws the underlying state.

## Calendar

`Monthly` and `CalendarEventStore` live under `ratatui::widgets::calendar` and require the `widget-calendar` feature plus a compatible `time` dependency. Check the project's enabled features before using them.

Official widget docs: <https://docs.rs/ratatui/0.30.2/ratatui/widgets/index.html>.
