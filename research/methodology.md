# Research methodology

Research date: 2026-11-30. This repository is an original synthesis. No book, paywalled
article, third-party skill file or copyrighted asset was copied. Third-party projects were
inspected for claims, licensing and differences in approach only.

## Questions

1. Which interface problems are objective defects, and which are contextual style signals?
2. Which recurring patterns are documented, and with what evidence quality?
3. What do authoritative platform and accessibility sources actually require?
4. How do existing design-quality systems work, and do they impose a visual identity?
5. How can a skill avoid becoming another generic aesthetic?

## Method

- Direct retrieval of primary specifications and standards: agentskills.io, W3C WCAG 2.2,
  Apple HIG, Android/Material documentation, Fluent 2.
- Expert guidance from Nielsen Norman Group, summarized in short paraphrases with dates.
- Empirical prevalence from HTTP Archive Web Almanac 2025 (Fonts, Accessibility, Performance).
- Anti-pattern field evidence from dated practitioner writing and open-source catalogs,
  explicitly graded as anecdotal or self-published unless independently measured.
- Inspection of open-source design-quality projects (license, scope, whether they prescribe
  aesthetics). No source code or rule text was copied.
- Triangulation: a pattern becomes a catalog rule only when it has either an objective failure
  mode, repeated documentation with context, or a clear usability rationale. Prevalence alone
  never creates a prohibition.

## Evidence grades

| Grade | Meaning | Examples |
|---|---|---|
| Standard | Normative or formal requirement | WCAG 2.2 |
| Platform authority | Vendor documentation for its own platform | Apple HIG, Android guides |
| Expert guidance | Experienced-practitioner heuristics, not pass/fail | NN/g articles |
| Empirical | Measured prevalence or controlled study | Web Almanac, NN/g sparkles study |
| Anecdotal / field report | Single author, small sample or community report | Practitioner blogs, HN threads |
| Opinion | Design judgment without measurement | Trend commentary |

## Limitations

- The web search integration returned HTTP 402/429 during the research session; discovery used
  direct retrieval of known primary URLs, GitHub APIs and field-guide source lists. Coverage is
  therefore not exhaustive and some sources may have been missed.
- No peer-reviewed study was found that identifies AI authorship of an interface from screenshots
  or CSS. Adjacent detector research concerns images and code and shows high error rates.
- Most UI-slop evidence is self-published; one author's 1,590-page scan has no authorship ground
  truth and an estimated 5–10% false-positive rate.
- Web Almanac figures come from automated lab checks and do not establish conformance or quality.
- Platform guidance changes frequently; entries include access dates and require periodic review.
- No live agent comparative trials were run as part of this phase; see `evals/results/`.

## Synthesis decisions

- Defects are separated from style signals; severity and confidence are independent.
- Every rule includes acceptable contexts and false positives.
- No rule prescribes a font, palette, grid, radius, component library or animation style.
- Trend entries are dated and reviewable; they are not permanent prohibitions.
- The skill is a craft-review aid, not an AI-authorship detector.
