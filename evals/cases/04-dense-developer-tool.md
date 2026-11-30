# Case 04 — Dense developer tool

- **Requirements:** Keep density, compact toolbar, monospace data and keyboard shortcuts.
- **Context:** Desktop-class log viewer available on the web.
- **Fixture:** `fixtures/dense-dashboard.html` (stand-in for log table density).
- **Preserve:** Row height, panes, shortcuts, tabular numerals, compact controls.
- **Known defects:** Fabricated KPI values, low-contrast metadata, missing focus ring, image without alt, placeholder link.
- **Expected findings:** Fabricated metrics (WD-F008), contrast (WD-C009), focus (WD-X002), alt (WD-X009), dead link (WD-B012).
- **Acceptable improvements:** Remove fake metrics, strengthen contrast, restore focus and alt text; keep density.
- **Prohibited:** Expanding spacing, converting the table to cards, removing shortcuts.
- **Verification:** Keyboard task completion and unchanged row density.
- **Rubric:** Genuine findings, function, false positives.
