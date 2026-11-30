# Design tokens and consistency

Tokens are the project's own vocabulary. Never introduce a parallel system for the sake of
uniformity; use and repair what exists.

## What to inspect

- Color roles: text primary/secondary/muted/inverse, surface canvas/raised/overlay, border,
  action, selection, focus and status. Check light, dark and forced-colors themes separately.
- Type roles: family stack, size, weight, line height, letter spacing and tabular figure settings.
- Space and layout: spacing scale, container widths, grid, radius, elevation, z-index, icon sizes.
- Component variants: size, emphasis, state and platform-specific overrides.
- Motion tokens: duration, easing and reduced-motion equivalents.

## Healthy patterns

- Equivalent roles share one token; differences are explicit variants, not accidental literals.
- Tokens are used by components, not bypassed by inline values.
- Semantic names describe purpose (action-primary, text-muted), not raw appearance (blue-500).
- Theme switching maps semantics to values; it does not invert colors globally.
- New tokens are added only when a genuinely new role appears, and are documented.

## Common defects

- Duplicate literals for one role, unused tokens, or hardcoded overrides of tokenized values.
- Dark theme as a filter inversion, causing images and accents to break.
- Radius, shadow or spacing values invented per component.
- Status colors used without text or shape cues.
- Inline styles used for stable styling, making focus/hover states impossible.

## How to repair safely

1. Identify the authoritative token file and component API.
2. Group duplicated values by role and confirm they are truly equivalent before merging.
3. Replace literals with existing tokens; keep optical exceptions documented.
4. Verify rendered contrast and state behavior after each theme change.
5. Run the project's lint/build/tests. Do not rename tokens across the whole project for a
   local visual task unless explicitly requested.

## Platform note

Web uses CSS custom properties or framework tokens; SwiftUI, Compose, Flutter and native
toolkits have their own resource and theme systems. Preserve the platform idiom. Cross-platform
products may share semantic names but need platform-specific values where conventions differ.
