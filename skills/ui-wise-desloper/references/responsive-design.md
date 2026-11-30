# Responsive and adaptive design

Rules: `catalog/responsive.json` (WD-R001–WD-R010). Responsive design is about content and
tasks across available space, not a single mobile-first or desktop-first recipe.

## Decide from content

- Choose breakpoints where content or task structure actually changes, not from device names.
- Prefer flexible containers and intrinsic sizing; use container queries where available.
- Test a range: 320, 390, 768, 1024, 1440 CSS px and the widths between them.
- Check long translations, large numbers, text scaling, zoom and orientation changes.

## Common findings

- Arbitrary breakpoints, horizontal overflow, fixed heights causing clipping or voids.
- Layout that ignores system text scaling or browser zoom (WD-R003/R008).
- Touch targets carried over unchanged from desktop (WD-R004).
- Safe-area, keyboard-avoidance and foldable/large-screen violations (WD-R005–R007).
- Responsive state lost on rotation or resize (WD-R010).

## Platform-specific expectations

- Web: WCAG reflow at 320 CSS px equivalent; 400% zoom without loss; logical properties for RTL.
- iOS: safe areas, Dynamic Type, size classes, rotation, Split View on iPadOS.
- Android: window-size classes (compact/medium/expanded), fold posture, insets, font scale.
- Desktop: resizable windows, multi-pane layouts, keyboard focus across panes.
- Cross-platform: share logic and tokens, adapt navigation and controls per host.

## Repair order

1. Fix overflow, clipping and hidden primary actions.
2. Support text scaling and zoom with flexible containers.
3. Adapt navigation and panes to available space.
4. Increase touch targets and respect insets.
5. Preserve state across configuration changes.

## Verification

Render at each supported size with real content and at least one long translation. Confirm no
horizontal scrolling except where intentional, focus remains visible, and state survives rotation
or resizing. Mark untested device classes explicitly.
