# Correction workflow

Correction is authorized, scoped change. The goal is a smaller diff that fixes real problems
without changing the product's identity or behavior.

## Sequence

1. **Restate the contract.** Locked choices, scope, platforms and behaviors. Re-read
   `user-intent.md` if the task is visual.
2. **Establish a baseline.** Capture or describe the same screens and states that will be
   rechecked. Save the current tests/build status where available.
3. **Fix in this order.**
   - Blocking function, safety and accessibility defects.
   - Task hierarchy, reading order, grouping and content accuracy.
   - Shared tokens and component variants used by many screens.
   - Local spacing, alignment, iconography, copy and decoration.
   - Optional polish only if it survives all previous steps.
4. **Remove before adding.** Delete redundant containers, badges, dividers, glows, animations
   and icons before considering replacements. Do not add a new motif to fill the space.
5. **Adapt alternatives to context.** For each rule, prefer the option that fits the product.
   A status badge in a monitoring tool stays; an identical badge on every marketing card goes.
6. **Implement minimally.** Edit existing components and tokens, not copies. Avoid new
   dependencies, framework changes and asset downloads. Preserve data, focus, keyboard behavior,
   translations and state.
7. **Verify and compare.** Re-render equivalent screens and states, run existing tests, check
   core flows and access paths, and compare before/after. Correct regressions immediately.
8. **Report.** Changes, reasons, preserved constraints, verification performed, residual
   conflicts and anything deliberately left unchanged.

## Repair patterns by problem type

- **Low contrast:** change the semantic foreground or background role; keep brand hue where
  possible; measure rendered result in every theme and state.
- **Weak hierarchy:** adjust role sizes/weights and grouping inside the existing type system;
  do not replace the font.
- **Inconsistent components:** consolidate duplicated variants into one component with tokens;
  preserve library semantics.
- **Decorative clutter:** remove elements with no status, category or action role; keep real
  indicators and user-requested effects.
- **Broken states:** implement honest loading, empty, error, offline and disabled feedback;
  bind progress and success to actual results.
- **Responsive breakage:** use flexible sizing and content-driven breakpoints; test long
  translations, zoom, text scaling and intermediate widths.
- **Weak copy:** replace vague claims with accurate product-specific language; never fabricate
  data, testimonials or functionality.
- **Motion problems:** remove perpetual decoration, stabilize layout movement and respect
  reduced-motion settings; keep motion that explains a real state change.

## When not to change

- The pattern is an explicit user requirement.
- It follows the platform convention or an established design system.
- Evidence is weak or the screen/state was not inspected.
- The change would break behavior, state, localization or accessibility.
- The current design is already coherent and the benefit would be only personal preference.

In these cases, document the decision and leave the code alone. Preserving a good interface is
a successful outcome.
