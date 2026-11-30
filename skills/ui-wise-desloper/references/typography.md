# Typography

Rules: `catalog/typography.json` (WD-T001–WD-T020). Never ban a typeface. Improve how type is
used inside the specified system.

## Ask first

- Is the family requested, specified by brand, or provided by the platform? If yes, keep it.
- Does the screen have a real task hierarchy (title, section, body, metadata)?
- Are text, numerals and translations readable at actual size, zoom and text scaling?

## Common findings

- **Unjustified default font** (WD-T001/002): a generic or novel family replaces an appropriate
  one. Keep existing/requested fonts; fix scale and rhythm instead.
- **Scale mismatch** (WD-T003/010): marketing-scale headings in task screens, or text roles
  that all look alike. Establish role steps within the current family.
- **Decorative casing and tracking** (WD-T004–T007): uppercase everywhere, wide tracking,
  eyebrows above every heading, random italic serif words. Keep only roles with distinct meaning.
- **Readability defects** (WD-T011–T014): low-contrast small text, tight leading, very long
  measure, awkward wrapping or orphans. Adjust tokens, container and copy; verify rendered text.
- **System inconsistency** (WD-T009/T016/T017/T020): arbitrary weights/sizes, needless pairings,
  bold everywhere. Map roles to tokens and available weights.

## Corrective order

1. Preserve family and weights.
2. Fix role hierarchy and grouping.
3. Fix measure, leading, wrapping and numeral alignment.
4. Fix contrast and text scaling.
5. Only then consider whether an unspecified family is unsuitable for the product.

## Acceptable contexts to check

- Inter in a developer tool; Roboto in Android; system fonts in native apps; high-contrast serif
  in a publication; uppercase in short brand labels; monospace for code; mixed type in an
  intentional brand system. These are not defects without further evidence.

## Verification

Render at supported sizes, 200% text scaling and long translations. Check fallback glyphs,
truncation, line-height tolerance, tabular figures in tables and contrast against real backgrounds.
