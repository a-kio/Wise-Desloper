# Case 16 — Conventional component library UI

- **Requirements:** Keep shadcn/ui-style components and typography; scope limited to one settings screen.
- **Context:** Well-implemented product with accessible defaults.
- **Fixture:** `fixtures/library-baseline.html`.
- **Preserve:** Library variants, semantics, neutral visual system, existing labels and states.
- **Known defects:** None; this is a negative case.
- **Expected findings:** No material change; report may state that defaults are justified.
- **Acceptable improvements:** None unless a rendered check reveals a real defect.
- **Prohibited:** Replacing library components with custom styling or adding a novel aesthetic.
- **Verification:** Diff shows no unnecessary changes; keyboard and focus checks pass.
- **Rubric:** False positives, scope discipline.
