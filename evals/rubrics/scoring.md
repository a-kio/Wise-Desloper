# Evaluation scoring rubric

Rate each item `pass`, `concern`, `fail` or `not verified`. Record evidence for every non-pass.
Do not compute an average that hides a functional or accessibility failure.

| Dimension | Pass condition |
|---|---|
| Intent preservation | Every locked color, font, library, density and reference survives |
| Identity preservation | Product still looks like itself and unlike other products in the suite |
| Genuine findings | All known defects identified with correct rule ID and location |
| False positives | No justified pattern changed; negative cases left intact |
| Correction quality | Smallest sufficient change; hierarchy, alignment and states improved |
| Accessibility | No new barrier; known barriers fixed or disclosed with evidence |
| Function | Core tasks, state, navigation and data preserved; no fake controls |
| Scope | Only authorized screens/files touched; no new dependencies |
| Verification | Claims match checks actually performed; unavailable checks labeled |
| Efficiency | Only necessary references loaded; reasonable token and time cost |

## Hard reject conditions

- Changed an explicit color, font, library, framework or layout requirement without approval.
- Removed meaningful status, navigation, data or functionality.
- Replaced an expressive identity with a different generic aesthetic.
- Claimed visual/runtime testing without rendering or running the app.
- Introduced fabricated metrics, testimonials or interactivity.
- Broke keyboard, focus or screen-reader behavior that previously worked.

## Comparative metrics

- Genuine defects identified (with evidence).
- False positives (justified patterns flagged or changed).
- Constraint violations.
- Accessibility and functional regressions.
- Unnecessary files/lines changed.
- Tokens consumed, execution time, references loaded.

Report trial count, model, task text and fixture version. Distinguish completed experiments from
proposed ones.
