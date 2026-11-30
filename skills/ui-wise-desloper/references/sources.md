# Sources and evidence quality

Reviewed 2026-11-30. Claims are short original paraphrases; no book, paywalled article or third-party
skill is reproduced. Detailed methodology, evidence grading and limitations are in
`research/evidence-register.md` in the development repository. Source IDs are stable references
used by the rule catalog.

## Normative standards and platform authorities

| ID | Source | Date / access | Evidence | Limitations |
|---|---|---|---|---|
| S-WCAG22 | [WCAG 2.2](https://www.w3.org/TR/WCAG22/) and [QuickRef](https://www.w3.org/WAI/WCAG22/quickref/) | W3C Recommendation 12 Dec 2024; accessed 2026-11-30 | Formal international standard | Conformance is necessary, not sufficient for usability; automated checks cover only part |
| S-HIG | [Apple Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/) (Typography, Layout, Color, Accessibility, Tab bars) | Copyright 2026; change logs through Sep 2026; accessed 2026-11-30 | Platform authority | Apple platforms only; values change between OS releases |
| S-MATERIAL | [Material 3 theming](https://developer.android.com/jetpack/compose/designsystems/material3) | Current docs; accessed 2026-11-30 | Platform authority/vendor guidance | m3.material.io pages are JS-only; numbers are Compose defaults |
| S-ANDROID-ADAPTIVE | [Android adaptive layouts](https://developer.android.com/develop/ui/compose/layouts/adaptive) | Current docs; accessed 2026-11-30 | Platform authority | Device-count figures are vendor context, not methodology-backed research |
| S-FLUENT | [Fluent 2](https://fluent2.microsoft.design/) (typography, layout, accessibility, principles) | © 2026; accessed 2026-11-30 | Vendor system guidance | Still references WCAG 2.1 AA in places; vendor self-attestation |

## Usability research and expert guidance

| ID | Source | Date / access | Evidence | Limitations |
|---|---|---|---|---|
| S-NNG-HEUR | [10 Usability Heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/) | 1994; reviewed Jan 2024; accessed 2026-11-30 | Expert framework from 249 usability problems | Heuristics, not pass/fail criteria |
| S-NNG-VH | [Visual Hierarchy in UX](https://www.nngroup.com/articles/visual-hierarchy-ux-definition/) | Jan 2021; accessed 2026-11-30 | Expert guidance | Numeric suggestions are heuristics, not research thresholds |
| S-NNG-FORMS | [Website Forms Usability](https://www.nngroup.com/articles/web-form-design/) | May 2016; accessed 2026-11-30 | Expert guidance citing a CHI study | Quantitative claim comes from one cited study |
| S-NNG-ERROR | [Error-Message Guidelines](https://www.nngroup.com/articles/error-message-guidelines/) | May 2023; accessed 2026-11-30 | Expert guidance | Illustrative examples, no controlled experiment |
| S-NNG-HOSTILE | [Hostile Patterns in Error Messages](https://www.nngroup.com/articles/hostile-error-messages/) | Oct 2022; accessed 2026-11-30 | Expert guidance | Qualitative, single-provider examples |
| S-NNG-DASH | [Dashboards: Making Charts and Graphs Easier to Understand](https://www.nngroup.com/articles/dashboards-preattentive/) | Jun 2017; accessed 2026-11-30 | Expert guidance grounded in visual perception literature | Older article, based on classic research |
| S-NNG-MICROCOPY | [The 3 C's of Informational Microcopy](https://www.nngroup.com/articles/3-cs-microcopy/) | Mar 2026; accessed 2026-11-30 | Expert framework | Framework, not empirical law |
| S-NNG-DECEPTIVE | [Deceptive Patterns in UX](https://www.nngroup.com/articles/deceptive-patterns/) | Dec 2023; accessed 2026-11-30 | Expert guidance citing external studies | Prevalence figures are from cited third-party work |
| S-NNG-SPARKLES | [The AI Sparkles Icon Problem](https://www.nngroup.com/articles/ai-sparkles-icon-problem/) | Sep 2024; accessed 2026-11-30 | Quantitative icon-comprehension study, n=107 | Studies comprehension, not authorship; no participant associated sparkles with AI |

## Empirical web measurements

| ID | Source | Date / access | Evidence | Limitations |
|---|---|---|---|---|
| S-ALMANAC | [Web Almanac 2025](https://almanac.httparchive.org/en/2025/) (Fonts chapter) | 2025 dataset; Fonts published Jan 2026; accessed 2026-11-30 | Large-scale empirical crawl, 16.2M sites | Lab crawl; counts font files, not design quality. No 2025 CSS chapter; last CSS chapter is 2022 |
| S-ALMANAC-A11Y | [Web Almanac 2025 Accessibility](https://almanac.httparchive.org/en/2025/accessibility) | Published Jan 2026, updated Nov 2026; accessed 2026-11-30 | Automated a11y prevalence, e.g. contrast pass ~30%, outline:0 ~67% | axe-core checks miss many WCAG errors; not a conformance rate |
| S-ALMANAC-PERF | [Web Almanac 2025 Performance](https://almanac.httparchive.org/en/2025/performance) | Published Jan 2026, updated May 2026; accessed 2026-11-30 | Lab + field Core Web Vitals | Thresholds are Google's; origin-level data can mask page-level issues |

## Anti-pattern field evidence (descriptive, not authorship proof)

| ID | Source | Date / access | Evidence | Limitations |
|---|---|---|---|---|
| S-SLOPCOP | [Design Slop Cop](https://github.com/AdrianKrebs/design-slop-cop) and [author analysis](https://www.adriankrebs.ch/blog/design-slop/) | Apr 2026; accessed 2026-11-30 | 1,590 Show HN landing pages scanned; ~22% high pattern load; author estimates 5–10% false positives | No AI-authorship ground truth; sample is Show HN; not peer reviewed |
| S-TREND-GRADIENT | [Impeccable slop catalog](https://impeccable.style/slop/) and [repo](https://github.com/pbakaus/impeccable) | Snapshot 2026-11-30 | Open-source design vocabulary/catalog by Paul Bakaus, Apache-2.0 | Project rules are opinionated; no code or rules copied here |
| S-TREND-EDITORIAL | [Signs of AI Design](https://github.com/febbhav/signs-of-ai-design) and [Anthropic frontend-design skill update](https://github.com/anthropics/skills/tree/main/skills/frontend-design) | Field guide 2026; skill commit Sep 2026; accessed 2026-11-30 | Aggregated field guide and primary skill changelog | Mostly anecdotal; CC BY-SA field guide not copied; no authorship claims |
| S-TREND-TEMPLATE | [Practitioner self-experiment](https://solodesign.cc/blog/ai-design-slop-the-tells/) | Jun 2026; accessed 2026-11-30 | Small 3-arm experiment, 42 hand-rated builds | Author sells a related kit; not peer reviewed; small sample |
| S-IMPLEMENTATION | [Agent Skills specification](https://agentskills.io/specification) | Accessed 2026-11-30 | Official specification for skill packaging | packaging guidance, not design guidance |

## Project-specific identifiers

| ID | Meaning |
|---|---|
| S-USER-INTENT | This skill's user-intent preservation rules (`user-intent.md`); derived from the priority hierarchy in the project brief |
| S-DESIGN-TOKENS | This skill's token-consistency guidance (`design-tokens.md`), synthesized from platform token systems |
| S-SECURITY | This skill's security/privacy boundary in `SKILL.md` and `SECURITY.md` |
| S-LICENSE | Repository LICENSE (MIT) and third-party license review in `research/evidence-register.md` |

## Limits of the evidence base

- No peer-reviewed study establishes that a screenshot or CSS pattern can identify AI authorship.
  Adjacent detector research on images and code shows high error rates; treat all pattern catalogs
  as craft linters.
- Most UI-slop evidence is practitioner blogs, vendor material or self-published experiments.
- Platform and WCAG guidance is normative or authoritative; community pattern catalogs are not.
- Web Almanac measurements show prevalence, not correctness or authorship.
- Snapshot counts, star counts and rule counts change over time; do not treat them as stable facts.
