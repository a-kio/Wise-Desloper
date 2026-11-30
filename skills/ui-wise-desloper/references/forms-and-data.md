# Forms and data interfaces

Rules: `catalog/forms-and-data.json` (WD-F001–WD-F016). Functional screens deserve the same
craft as marketing pages, with density and accuracy as primary constraints.

## Forms

- Keep persistent labels; placeholders are examples, not labels (WD-F002).
- Mark required fields accessibly and show formats before input (WD-F005).
- Validate at sensible boundaries, show specific errors near the field and preserve input
  (WD-F003, WD-F014).
- Avoid unnecessary steps and decorative progress indicators (WD-F006/F007).
- Use consistent field sizing and alignment from existing tokens (WD-F004).

## Dashboards and data

- Use real data with units, periods and sources; label fixtures clearly (WD-F008).
- Choose charts by data task: bars and lines for comparison, tables for exact values; avoid
  decorative 3D, gradients and unnecessary charts (WD-F009–F011).
- Use honest scales and baselines; annotate truncated axes (WD-F012).
- Align tables by data type, keep headers clear and avoid excessive padding (WD-F013).
- Show active filters and sort state; do not hide core values behind hover (WD-F014/F015).
- Distinguish loading, empty, error and offline states with next actions (WD-F016).

## Platform note

Dense desktop tools should remain dense. Improve scanning through alignment, grouping, keyboard
workflows and state clarity rather than converting a table into spacious cards. Mobile data
views need prioritization and touch-safe controls, not a literal stack of desktop panes.

## Verification

Complete representative tasks with real and edge-case data: empty, one item, very large counts,
long strings, failed requests and slow connections. Check sorting/filtering persistence and
screen-reader access to chart equivalents.
