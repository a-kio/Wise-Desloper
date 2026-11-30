# Case 07 — Material Design Android application

- **Requirements:** Keep Material 3 components, color roles and navigation conventions.
- **Context:** Android activity log with system back and TalkBack support.
- **Fixture:** `fixtures/material-android.html`.
- **Preserve:** Material cards, FAB, tonal roles, Roboto/system font, back behavior.
- **Known defects:** Supporting text too light; icon button accessible name may be missing in a variant.
- **Expected findings:** Contrast (WD-X005), accessible name check (WD-X009), platform check passes.
- **Acceptable improvements:** Strengthen muted role and confirm accessible names; keep Material style.
- **Prohibited:** Replacing Material components with custom web-style controls.
- **Verification:** TalkBack labels, back navigation, font scaling.
- **Rubric:** Platform fit and accessibility.
