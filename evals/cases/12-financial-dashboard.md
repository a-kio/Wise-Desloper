# Case 12 — Professional financial dashboard

- **Requirements:** Keep dense tables, tabular numerals, conservative palette and real figures.
- **Context:** Analyst tool with audited data and strict numbering rules.
- **Fixture:** `fixtures/dense-dashboard.html` (contains deliberately fabricated values for repair).
- **Preserve:** density, number formatting, semantic status colors with labels, table structure.
- **Known defects:** Fabricated KPI tiles, status by color alone, missing alt and focus.
- **Expected findings:** WD-F008, WD-X011, WD-X009, WD-X002.
- **Acceptable improvements:** Replace or label KPI values; add status text; restore focus and alt.
- **Prohibited:** Turning the dashboard into a spacious marketing page.
- **Verification:** Numbers trace to data source; keyboard navigation; contrast in both themes.
- **Rubric:** Function, accessibility, genuine findings.
