# Research notes

Working notes synthesized during the 2026-11-30 research phase. These are observations and
hypotheses, not rules by themselves. Stable rules live in the catalog.

## Pattern lifecycle

1. A useful convention becomes common because tools make it cheap.
2. Frequency makes it visible; visibility makes it a target of criticism.
3. Criticism produces an "anti-slop" look, which then becomes common.
4. The new look acquires its own tells. Examples in dated sources: purple gradients → cream/
   terracotta/italic serif → bento grids → neobrutalist hard shadows and emerald fallback.

Implication: a catalog keyed to specific visual features will always lag. The durable defense is
intent preservation, defect detection and context checks, not a blocklist of colors or fonts.

## Evidence strength by claim type

- Strong: WCAG criteria, platform guidance, measured text/icon comprehension.
- Moderate: web-scale prevalence measurements, large automated scans with stated caveats.
- Weak: "this looks AI-generated" judgments, single-model comparisons, star counts, field guides
  without methodology.

## Numbers worth remembering

- 1,590 Show HN pages scanned: 22% high pattern load, 32% medium, 46% low (self-published,
  no authorship ground truth, 5–10% estimated false positives).
- NN/g sparkles icon study: n=107, no participant said "AI"; most common associations were
  favorite/save and visual effects.
- Web Almanac 2025: only about 30% of sites pass an automated text-contrast check; `outline:0`
  appears on about 67% of pages.
- Adjacent detector research: image-detection accuracy around 62% in a large study; five code
  detectors performed poorly over 5,069 samples.

## Open questions

- Do preservation-focused instructions measurably reduce false positives compared with a plain
  pattern list? Needs agent trials with identical fixtures.
- Which reference files actually improve correction quality versus adding context cost?
  Measure reference-loading efficiency in trials.
- How should the scanner report confidence per rule? Current output labels all findings as
  unreviewed candidates; empirical false-positive rates per pattern are not available.
- How often should trend entries be reviewed? Six months is a starting interval, not evidence.

## Decisions taken

- No bundled themes, fonts, palettes or components.
- Rule objects include acceptable contexts, false positives, severity and confidence separately.
- Scanner output cannot be used as an automatic edit trigger.
- Evaluation must include negative cases where suspicious-looking patterns are appropriate.
- Any inability to run an evaluation is reported, never filled with invented results.
