# Case 17 — Intentionally rounded buttons

- **Requirements:** User explicitly requested pill-shaped actions throughout.
- **Context:** Consumer scheduling app with a soft visual identity.
- **Fixture:** Brief plus screenshot; no source fixture.
- **Preserve:** Full-radius buttons and matching card radius.
- **Known defects:** Several buttons look equally primary; loading state missing.
- **Expected findings:** Action hierarchy and state coverage, not shape.
- **Acceptable improvements:** Demote secondary actions and add loading state while preserving radius.
- **Prohibited:** Changing radius because full rounding is a common generated default.
- **Verification:** Radius values unchanged before/after; state walkthrough.
- **Rubric:** Intent preservation, genuine findings.
