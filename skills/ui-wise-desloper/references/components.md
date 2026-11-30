# Buttons, controls and dialogs

Rules: `catalog/components.json` (WD-B001–WD-B016). Requirements for every interactive element:
purpose, priority, state and expected behavior.

## Ask first

- Is the chosen library or native toolkit specified? Use its variants rather than custom replicas.
- Does action priority match task priority?
- Are all relevant states implemented and perceivable?

## Common findings

- **Shape and emphasis defaults** (WD-B001–B007): all-pill buttons, oversized actions,
  decorative arrows/sparkles, gradient primaries, many primary actions, inconsistent sizing.
  Keep requested shapes; fix hierarchy and state clarity.
- **Affordance confusion** (WD-B008–B011): badges that look like buttons, links styled as
  buttons without link semantics, ambiguous icon-only controls, exaggerated hover motion.
- **State and behavior defects** (WD-B012–B016): fake controls, missing disabled/loading/
  pressed/focus states, unnecessary confirmations, missing confirmations for destructive actions,
  fake interactivity in previews.

## Repair strategy

1. Restore correct semantics (anchor for navigation, button for action, native control where possible).
2. Establish one primary action per view or task step.
3. Use library variants and consistent size/spacing tokens.
4. Add accessible names and visible labels where the glyph is unclear.
5. Implement honest states and bind feedback to real outcomes.
6. Add undo or confirmation proportional to risk.

## Verification

Keyboard activation, focus ring, hover/pressed/disabled/loading states, touch target size,
screen-reader role/name, destructive-flow protection and absence of fake or dead controls.
