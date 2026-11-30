# Accessibility baseline

Rules: `catalog/accessibility.json` (WD-X001–WD-X020). Use WCAG 2.2 for web and the applicable
platform guidance elsewhere. Automated checks cover only part of conformance; human and
assistive-technology testing is required for claims.

## Web essentials (WCAG 2.2, W3C Recommendation 12 December 2024)

- **Contrast:** 4.5:1 normal text, 3:1 large text, 3:1 UI components and states; exceptions apply.
  Measure rendered composites, not only token values.
- **Keyboard:** all functionality operable by keyboard; visible, unobscured focus (2.4.7,
  2.4.11/12); no keyboard traps; logical focus order.
- **Targets:** 2.5.8 minimum 24×24 CSS px with defined exceptions; 2.5.5 AAA suggests 44×44.
  Platform guidance may require larger.
- **Semantics:** labels or instructions (3.3.2), error identification/suggestion (3.3.1/3.3.3),
  status messages announced without moving focus (4.1.3), correct landmarks and headings.
- **Motion:** animation from interaction can be disabled (2.3.3 AAA); avoid flashing (2.3.1).
- **Reflow and text:** 320 CSS px equivalent without horizontal scrolling (1.4.10), resize text
  (1.4.4), text spacing (1.4.12), orientation (1.3.4).
- **Input modality:** do not rely on color, hover, drag or gesture alone (1.4.1, 2.5.7).
- **Localization:** correct `lang`, direction and locale formatting; support RTL and large text.

## Platform notes

- Apple HIG: Dynamic Type (aim 200%), system fonts, safe areas, 44×44 pt default targets,
  Reduce Motion, VoiceOver semantics; system materials may be retained.
- Android/Material: TalkBack semantics, font scaling, insets, adaptive layouts, navigation back.
- Fluent: logical heading order, focus management around dialogs, reflow to 320 px / 400% zoom,
  text 4.5:1 and non-text 3:1, documented focus order.

## Conflict rule

Accessibility obligations rank above style preferences but below explicit user requirements in
authority. When a locked visual choice fails, keep its intent and adjust roles or implementation;
if it cannot be resolved, disclose the conflict and its impact. Never claim conformance from a
scanner result or a single screenshot.

## Verification checklist

Keyboard-only task completion; focus visible in every state and under overlays; screen-reader
name/role/state for controls and status; contrast in all themes and states; 200% text and 400%
zoom; touch target measurement; reduced motion; RTL and long translations; error recovery.
