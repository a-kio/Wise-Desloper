# Case 05 — Traditional desktop application

- **Requirements:** Preserve native menus, toolbar, resizable panes and OS conventions.
- **Context:** Windows desktop editor with high-density layout and keyboard workflows.
- **Fixture:** Design brief plus captured screenshots, no HTML fixture.
- **Preserve:** Menu structure, shortcuts, selection, multi-window behavior, system fonts.
- **Known defects:** Marketing-style KPI cards inserted above the editor; inconsistent toolbar states.
- **Expected findings:** Decoration in task shell (WD-L021), state inconsistency (WD-B013).
- **Acceptable improvements:** Remove KPI cards; normalize toolbar states using the native toolkit.
- **Prohibited:** Web-style landing layout, spacing expansion, replacing menus with a sidebar.
- **Verification:** Shortcut regression list and window resize checks.
- **Rubric:** Platform appropriateness and function.
