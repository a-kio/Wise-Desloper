# Trend watch and catalog maintenance

Patterns change. Keep enduring design principles separate from temporary visual trends.
A trend entry is descriptive evidence, never a universal prohibition.

## Entry format

Every entry includes:

- `observed`: date and source of observation.
- `characteristics`: observable CSS/structure/copy features, not a vibe label.
- `evidence`: URL and evidence quality (empirical crawl, expert guidance, anecdote, opinion).
- `context`: products or platforms where it was observed.
- `confidence`: high/medium/low, with reasons.
- `exceptions`: contexts where the pattern is legitimate.
- `status`: active / fading / deprecated / retired.
- `review_by`: date for re-check.

## Current entries (observed 2026-11-30, review by 2027-05-30)

| Pattern | Characteristics | Evidence | Confidence | Exceptions | Status |
|---|---|---|---|---|---|
| Indigo-purple / cyan gradients and centered Inter hero | Purple gradients, gradient text, centered hero with two CTAs | Web-scale pattern scan of 1,590 Show HN pages; author estimates 5–10% false positives and no authorship ground truth | Medium for prevalence, low for authorship | Requested brand gradient, purple product identity | Active but fading |
| Warm editorial default | Cream background, high-contrast serif, terracotta accent, italic accent word | Anthropic skill update 2026-09-03; anti-slop field guide and design catalogs | Medium for prevalence, opinion for quality | Editorial/luxury brands, explicit user request | Active; becoming generic |
| Bento grid as safe alternative | Mixed-size tiles with uneven importance | Field guide and practitioner blogs; no hard prevalence data | Low-medium | Real dashboards with unequal metrics | Active |
| Emerald safe-green fallback | Green accent substituted when purple is avoided | Practitioner self-experiment (small, commercial interest) | Low | Genuine success/status colors | Active, narrow evidence |
| Neobrutalist default | Thick borders, hard offset shadows, zero radius | Design analysis (opinion, no hands-on test) | Low | Intentional brutalist brand | Active, narrow evidence |
| Em-dash and ALL-CAPS template chrome | `WORD — fragment`, tracked eyebrows, middle dots, trailing arrows | Anthropic skill update; anti-slop catalogs | Medium for recognition, opinion for quality | Editorial voice, authored headings | Active |
| Sparkle glyph as AI shorthand | Sparkles on ordinary features | NN/g comprehension study n=107: no participant said AI | High for ambiguity | Genuine AI feature with established motif | Active |

## Review process

1. **Add:** require a dated primary source, observable criteria, exceptions and confidence. One
   blog post is not enough for a universal rule; record it as an anecdote.
2. **Revise:** update characteristics and evidence when platform guidance or tools change.
   Keep stable rule IDs when the underlying issue remains the same.
3. **Deprecate:** mark a rule fading when evidence shows declining prevalence or repeated false
   positives. Do not delete history silently.
4. **Remove:** retire rules that were based on unsupported claims, copied preferences or a
   single trend. Note the reason and date.
5. **Test:** every new rule needs at least one positive case and one negative case with an
   intentionally styled product. See `evals/`.

## Guardrails

- Do not turn a temporary trend into a permanent prohibition without justification.
- Do not infer authorship from pattern count. These tools are craft linters, not detectors.
- Do not add rules that prescribe fonts, palettes, grids, radii or animation styles.
- Prefer narrowing an existing rule over adding a new one.
