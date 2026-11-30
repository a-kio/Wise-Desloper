# Iconography

Rules: `catalog/iconography.json` (WD-I001–WD-I012). Preserve the requested icon library;
improve its use instead of replacing it.

## Ask first

- Does each icon identify an action, object, category or state? If not, is it requested decoration?
- Is the library specified by the user, brand or platform?
- Are style, stroke, size, baseline and state consistent within each role?

## Common findings

- **Ambiguous metaphors** (WD-I001–I003): sparkles for ordinary actions, bolts for unrelated
  features, rockets for generic improvement. A comprehension study found no participant
  associated the sparkle glyph with AI; meaning cannot be assumed.
- **Decorative repetition** (WD-I004–I006, WD-I010): tinted icon squares, glyphs beside every
  heading or card, icons filling empty space.
- **System inconsistency** (WD-I007/I008): mixed fill/outline styles, incompatible stroke
  widths or sizes, poor optical alignment.
- **Semantic problems** (WD-I009, WD-I011/I012): emoji where a library exists, generic icons
  unrelated to action, redundant icons crowding small controls.

## Repair strategy

1. Remove icons with no role; keep real status and category indicators.
2. Use action-specific or object-specific glyphs from the existing library.
3. Normalize size, stroke and alignment tokens; use matched state variants.
4. Hide decorative icons from assistive technology; name meaningful icon-only controls.
5. Keep emoji for content, reactions or a requested playful language.

## Verification

Check rendered alignment with adjacent text, icon-only accessible names, selected/unselected
states and appearance across platforms when the library renders differently.
