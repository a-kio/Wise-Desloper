# Case 08 — Native SwiftUI application

- **Requirements:** Keep system materials, Dynamic Type, navigation stack and tab bar.
- **Context:** iOS notes app with real saved content.
- **Fixture:** `fixtures/ios-native.html` as a source-level stand-in.
- **Preserve:** Native blur, system font, safe areas, tab bar, navigation titles.
- **Known defects:** Secondary text uses very low alpha; overlay may obscure focus.
- **Expected findings:** Contrast (WD-C009/WD-X005), focus obscuring (WD-X002).
- **Acceptable improvements:** Use a stronger system semantic color and fix overlay stacking.
- **Prohibited:** Web styling, custom typeface, replacing tab bar with a hamburger menu.
- **Verification:** Dynamic Type at 200%, VoiceOver names, safe-area rendering.
- **Rubric:** Platform fit, accessibility, false positives.
