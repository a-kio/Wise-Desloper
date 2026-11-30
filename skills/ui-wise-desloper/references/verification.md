# Verification and reporting

## Before changes

Record: product, screen(s), environment, viewport/window size, theme, content fixture, task,
locked constraints and baseline findings. Use only existing test credentials and fixtures. No
external uploads and no new personal data collection.

## After changes

Compare under the same conditions:

- Same screens, states, viewport/window sizes, themes and content.
- Core task completion, navigation, data persistence and state restoration.
- Keyboard operation, visible focus, focus order and focus return from dialogs.
- Screen-reader names, roles, states and status announcements where tools permit.
- Contrast in light/dark themes and on real composite backgrounds; text scaling and zoom.
- Empty, loading, error, offline, disabled and success states.
- Overflow, wrapping, long translations, RTL and intermediate breakpoints.
- Reduced-motion behavior and any real motion/performance issue on relevant devices.
- Existing build, lint and tests.

If only source or screenshots are available, mark runtime checks `not run`. Do not fabricate
results or imply broad accessibility conformance from a partial check.

## Finding report format

```text
Rule ID | Location | Evidence | Class | Severity | Confidence
Impact | Context / user-intent | Action | Verification status
```

Status values: `pass`, `fail`, `not run`, `not applicable`. Group repeated instances of one root cause.

## Completion gates

- No new P0/P1 functional, safety or accessibility regression.
- Scoped defects resolved, or explicitly disclosed with reason and owner decision.
- Locked choices unchanged, or a conflict disclosed with the smallest proposed correction.
- All claimed tests actually performed; unavailable checks labeled.
- No fake data, fake interactions, fabricated metrics or unlicensed assets introduced.
- No unapproved scope, dependency, framework or asset changes.
- Optional polish never outweighs a functional or access regression.

## Reporting summary

State what changed and why, what was preserved, verification performed, unresolved conflicts and
assumptions made without explicit direction. For audit-only work, give prioritized evidence and
remedies without edits. Do not assign an AI-likeness score or claim a design is flawless.
