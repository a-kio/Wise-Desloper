# Working principles

Short, durable rules for making interface decisions. These are prompts for judgment, not
pass/fail thresholds. The catalog supplies observable criteria; this file supplies orientation.

## Quality is fit, not style

- A design is good when it supports the product's task, audience, platform and identity.
  It does not have to look modern, minimal, editorial, dense or expressive.
- Never replace one generic aesthetic with another. If you remove a reflex gradient, do not
  install a reflex serif, cream palette or bento grid in its place.
- Different products should still look different after this skill is applied. The recognizable
  outcome should be an absence of careless decisions.

## Preserve intent first

- Explicit instructions outrank every heuristic in this skill.
- Existing brand, tokens, components and conventions outrank personal taste.
- When a constraint conflicts with access or function, keep the constraint's intent, change
  its role or implementation, and disclose the residual conflict.
- A pattern that looks like a generated default may still be correct for this product.

## Diagnose before editing

- Separate what you can observe from what you infer. Screenshot and source evidence are not
  proof of authorship or of a user's intent.
- Classify `DEFECT`, `DEFAULT`, `INTENTIONAL`, `UNKNOWN` before proposing a change.
- Keep severity and confidence separate. Weak evidence for a suspicious pattern is advisory,
  not critical.
- Group repeated instances by root cause; fix shared components before individual pixels.

## Hierarchy and structure

- Identify the primary task, then make it the most legible and reachable thing on the screen.
- Group related information more closely than unrelated information.
- Choose structure from content: prose, lists, tables, panes, cards or media. Cards are one
  option, not a default container.
- Align on meaningful edges and baselines. Use spacing to express relationship strength.
- Preserve density when the product needs density. Whitespace is not a virtue by itself.

## Craft within the chosen language

- Improve typography through role hierarchy, measure, leading, wrapping and contrast — keep
  the specified family.
- Use semantic color roles and verify contrast on real rendered backgrounds, including themes.
- Icons, badges and decoration must communicate something or be removed.
- Motion should communicate state, continuity or orientation; support reduced motion.
- Copy should be accurate, specific and restrained. Never invent data, quotes or claims.

## Interaction integrity

- Every interactive element communicates purpose, priority, state and expected behavior.
- Use native or established components; keep keyboard, touch, screen-reader and focus behavior.
- Loading, empty, error, offline and disabled states are part of the interface, not edge cases.
- Destructive or irreversible actions need proportional protection; harmless actions should
  not be burdened with confirmation.
- No fake controls, fake status, fake metrics or fake screenshots presented as real.

## Platform respect

- Web, iOS, Android, macOS, Windows, desktop tools, games and extensions have different
  conventions. Apply the host platform's guidance, not a universal template.
- Cross-platform products can share logic and identity while adapting navigation and controls.
- If platform testing is unavailable, state that limitation instead of assuming parity.

## Smallest sufficient change

- Prefer correcting a token, variant or component to restyling many screens.
- Remove redundant layers before adding new ones.
- Do not introduce dependencies, framework migrations or new assets for a cosmetic fix.
- A successful audit can recommend nothing. A successful repair can be a one-line change.

## Evidence and honesty

- Render before claiming visual verification. Compare before/after under the same conditions.
- Run the checks you claim to have run; label not-run checks as such.
- Automated scans and static analysis produce candidates, not verdicts or conformance claims.
- Report preserved constraints, residual conflicts and limitations alongside changes.
