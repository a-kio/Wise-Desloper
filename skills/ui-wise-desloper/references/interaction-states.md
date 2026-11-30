# Interaction states

A control's visual design is incomplete until its states are defined. Use the states that
actually apply to the component; do not invent states for static content.

## Required coverage

| State | Question |
|---|---|
| Default | Is the purpose and priority clear? |
| Hover / pointer | Is feedback subtle, stable and not the only way to reveal content? |
| Focus | Is the indicator visible, unobscured and distinct from other states? |
| Pressed / active | Does the control acknowledge activation without moving the target? |
| Disabled | Is it visibly unavailable, with an explanation when useful? Is it truly non-operable? |
| Loading / busy | Is progress honest and the control protected from duplicate submission? |
| Success | Did the action actually complete, and is feedback announced? |
| Error | What failed, why, and what can the user do next? |
| Empty | Is the absence explained, with a relevant next action? |
| Offline / permission | Is the limitation clear, with recovery when possible? |
| Selected / expanded | Is state communicated with more than color? |

## Common failures

- Only a default state exists (WD-B013/WD-Z013).
- Hover reveals essential actions, excluding keyboard and touch users (WD-X008).
- Focus is removed with `outline: none` and no replacement (WD-X002).
- Disabled appearance is used for an active control, or active controls look disabled.
- Success or progress is shown before the operation completes (WD-A012).
- Loading, error and empty states are visually identical (WD-F016).
- Dialogs do not move, contain or restore focus (WD-X012).

## Implementation guidance

- Prefer native controls and library variants whose states are already implemented.
- Use semantic state attributes (`disabled`, `aria-pressed`, `aria-expanded`, `aria-busy`,
  `aria-current`, `aria-invalid`) that match visual state.
- Announce status changes with `role=status` or `role=alert` without unnecessary focus changes.
- Keep geometry stable on hover/press; use color, border or elevation changes.
- Test every state in each theme and at supported text scaling.

## Verification

Interact with each component by keyboard, pointer and touch where applicable. Capture states
under realistic timing (slow network, failure, empty data) and confirm that feedback matches the
true system state.
