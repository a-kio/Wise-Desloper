# Motion

Rules: `catalog/motion.json` (WD-A001–WD-A012). Motion should improve feedback, continuity,
orientation or communication. It is not a signal of craftsmanship by itself.

## Ask first

- What state change does the animation explain?
- Does it delay access to content, move targets or interrupt reading?
- Is there a reduced-motion equivalent?

## Common findings

- **Decorative motion** (WD-A001–A007): everything animates on load, repeated scroll reveals,
  uniform fade-and-slide, perpetual floating, unnecessary parallax, exaggerated button scaling,
  inappropriate bouncy easing.
- **Interaction problems** (WD-A008–A010): slow transitions, animation during reading, layout
  movement on interaction.
- **Accessibility and honesty** (WD-A011/A012): missing reduced-motion support and progress
  indicators that misrepresent real state.

## Repair strategy

1. Remove motion with no communicative role.
2. Match motion to the change: appear, expand, reorder or dismiss.
3. Keep target geometry stable and transitions short for frequent actions.
4. Respect `prefers-reduced-motion` and platform reduce-motion settings.
5. Bind progress and success signals to actual results, with retry or rollback where needed.

## Verification

Render with reduced motion enabled and disabled. Check for layout shift, focus visibility,
perpetual animation cost and honest progress on slow/failed operations.
