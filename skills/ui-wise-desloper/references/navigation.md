# Navigation

Rules: `catalog/navigation.json` (WD-N001–WD-N012). Navigation should reflect the product's
information architecture and the host platform — not a copied app shell.

## Ask first

- What are the actual destinations and their hierarchy?
- Is there one primary navigation system, with secondary systems in distinct roles?
- Do active state, back behavior and deep links work across supported platforms?

## Common findings

- **Structure mistakes** (WD-N001–N004, WD-N012): generic sidebar, redundant icons, too many
  groups, hidden primary items in collapsible sections or dropdowns.
- **Orientation failures** (WD-N005–N007): weak active state, competing navigation systems,
  fake breadcrumbs.
- **Workflow failures** (WD-N008–N011): crowded headers, platform-incompatible mobile navigation,
  inconsistent back behavior, broken deep links.

## Repair strategy

1. Map real destinations and remove navigation that duplicates them.
2. Make one system primary; give secondary systems a clear role (local tabs, breadcrumbs).
3. Use a visible active state with `aria-current` and a non-color cue.
4. Follow platform navigation conventions while preserving visual identity.
5. Test back, escape, history and deep links with realistic entry points.

## Platform notes

- iOS/iPadOS: tab bars for top-level destinations, navigation stacks for drill-down, sidebar on
  iPadOS where appropriate; badges only for critical information.
- Android: bottom navigation, navigation rail or drawer by window class; system back must be coherent.
- Desktop/web: sidebars can be appropriate for deep hierarchies; preserve resizing and shortcuts.

## Verification

Keyboard traversal, screen-reader landmarks, active announcement, back/escape/history, deep-link
entry and behavior at narrow and wide sizes.
