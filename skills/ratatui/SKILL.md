---
name: ratatui
description: Use as the router for Rust Ratatui work; choose the smallest matching Ratatui module instead of loading every module.
---

# Ratatui

Ratatui 0.30 API guidance. Match the task to one module; add another only when the work crosses its boundary. Use `tui-design` separately for product design, accessibility, motion, and terminal capability policy.

| Module | Load when |
|---|---|
| [basics](../ratatui-basics/SKILL.md) | App structure, event loop, drawing, terminal lifecycle, backends, or render tests |
| [layout](../ratatui-layout/SKILL.md) | `Layout`, `Constraint`, `Rect`, `Flex`, sizing, spacing, or responsive splits |
| [widgets](../ratatui-widgets/SKILL.md) | Built-in widgets, selection/scroll state, overlays, or custom rendering |
| [styling](../ratatui-styling/SKILL.md) | `Style`, `Color`, `Modifier`, `Text`, `Line`, `Span`, or themes |

Read only the specific reference linked for the current question. The modules are independent skill books; this router contains no API details to duplicate them.

[Import provenance and verification](references/provenance.md) is excluded from automatic injection.
