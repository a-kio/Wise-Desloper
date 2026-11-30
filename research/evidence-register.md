# Evidence register

All sources accessed 2026-11-30. Claims are paraphrased; no source text is reproduced.
Short IDs match `skills/ui-wise-desloper/references/sources.md`.

## Standards and platform authorities

| ID | Source and URL | Date | Key evidence | Grade | Limitations |
|---|---|---|---|---|---|
| S-WCAG22 | https://www.w3.org/TR/WCAG22/ ; https://www.w3.org/WAI/WCAG22/quickref/ | Recommendation 2024-12-12 | Contrast 4.5:1/3:1, focus visible, target size 24×24 minimum, status messages, reflow, reduced motion | Standard | Conformance necessary but not sufficient; automated checks partial |
| S-HIG | https://developer.apple.com/design/human-interface-guidelines/ (Typography, Layout, Color, Accessibility, Tab bars) | ©2026, change logs through 2026-09 | Dynamic Type aim 200%; 44×44 pt default targets; semantic colors; safe areas; tab bars for top-level navigation; Reduce Motion | Platform authority | Apple platforms only; values change by OS |
| S-MATERIAL | https://developer.android.com/jetpack/compose/designsystems/material3 | Current 2026 | M3 theming = color/typography/shape; role-based contrast; type scale; component emphasis; tonal elevation | Platform authority | JS-only m3.material.io pages; Compose defaults are examples |
| S-ANDROID-ADAPTIVE | https://developer.android.com/develop/ui/compose/layouts/adaptive | Current 2026 | Window-size classes; list-detail at expanded widths; fold posture; support keyboard/mouse/stylus | Platform authority | Device-count statistic lacks methodology on page |
| S-FLUENT | https://fluent2.microsoft.design/ (typography, layout, accessibility) | ©2026 | Proximity as relationship; 4-px spacing ramp; sentence case; 4.5:1 text / 3:1 non-text; reflow 320px/400%; focus management | Platform authority | References WCAG 2.1 AA in places; vendor self-attestation |

## Usability research and expert guidance

| ID | Source and URL | Date | Key evidence | Grade | Limitations |
|---|---|---|---|---|---|
| S-NNG-HEUR | https://www.nngroup.com/articles/ten-usability-heuristics/ | 1994, reviewed 2024-01 | Ten heuristics from factor analysis of 249 usability problems | Expert | Heuristics, not thresholds |
| S-NNG-VH | https://www.nngroup.com/articles/visual-hierarchy-ux-definition/ | 2021-01 | Hierarchy through contrast, scale, grouping; squint test; do not rely on color alone | Expert | Numeric suggestions are heuristics |
| S-NNG-FORMS | https://www.nngroup.com/articles/web-form-design/ | 2016-05 | Short forms, single column, persistent labels, format guidance, specific errors; cites 78% vs 42% first-try success in a CHI study | Expert + cited empirical | Quantitative claim from one cited paper |
| S-NNG-ERROR | https://www.nngroup.com/articles/error-message-guidelines/ | 2023-05 | Errors near source, plain language, constructive, preserve input, redundant cues | Expert | Illustrative examples |
| S-NNG-HOSTILE | https://www.nngroup.com/articles/hostile-error-messages/ | 2022-10 | Premature validation and red styling of non-errors increase load | Expert | Qualitative |
| S-NNG-DASH | https://www.nngroup.com/articles/dashboards-preattentive/ | 2017-06 | Prefer length/position over angle/area; avoid 3D; dashboards for at-a-glance action | Expert grounded in perception research | Older article |
| S-NNG-MICROCOPY | https://www.nngroup.com/articles/3-cs-microcopy/ | 2026-03 | Clarity, concision, then character; character should not override clarity | Expert | Framework |
| S-NNG-DECEPTIVE | https://www.nngroup.com/articles/deceptive-patterns/ | 2023-12 | Deceptive patterns harm users; examples of obstruction, sneaking, confirmshaming | Expert + cited studies | Prevalence numbers from third-party work |
| S-NNG-SPARKLES | https://www.nngroup.com/articles/ai-sparkles-icon-problem/ | 2024-09 | n=107 icon study: no participant associated sparkles with AI; associations were favorite/save, visual effects, important info | Empirical | Comprehension, not authorship |

## Empirical web measurements

| ID | Source and URL | Date | Key evidence | Grade | Limitations |
|---|---|---|---|---|---|
| S-ALMANAC | https://almanac.httparchive.org/en/2025/fonts | Published 2026-01, updated 2026-02 | Web fonts on ~88% sites; ~72% self-host; median font ~35 KB | Empirical | Counts font files, not visual quality; no 2025 CSS chapter |
| S-ALMANAC-A11Y | https://almanac.httparchive.org/en/2025/accessibility | Published 2026-01, updated 2026-11 | Contrast check passes ~30%; outline:0 on ~67%; focus-visible ~24%; placeholders as sole naming ~53% | Empirical | Automated axe checks cover fewer than half of WCAG errors |
| S-ALMANAC-PERF | https://almanac.httparchive.org/en/2025/performance | Published 2026-01, updated 2026-05 | Good Core Web Vitals 48% mobile / 56% desktop; images are LCP on 76% mobile | Empirical | Lab + field mix; thresholds are Google's |

## Anti-pattern field evidence

| ID | Source and URL | Date | Key evidence | Grade | Limitations |
|---|---|---|---|---|---|
| S-SLOPCOP | https://github.com/AdrianKrebs/design-slop-cop ; https://www.adriankrebs.ch/blog/design-slop/ | 2026-04 | 1,590 Show HN pages; 22% high pattern load, 32% medium; author estimates 5–10% false positives | Field report | No authorship ground truth; self-published; HN sample |
| S-TREND-GRADIENT | https://github.com/pbakaus/impeccable ; https://impeccable.style/slop/ | Snapshot 2026-11 | Open-source design vocabulary with slop catalog; no single prescribed aesthetic; Apache-2.0 | Field / opinion | Rule counts vary by source; project is opinionated |
| S-TREND-EDITORIAL | https://github.com/febbhav/signs-of-ai-design ; https://github.com/anthropics/skills/tree/main/skills/frontend-design | Field guide 2026; skill commit 2026-09-03 | Cream/serif/terracotta and template chrome described as defaults; field guide assigns reliability labels and false positives | Anecdotal aggregate + primary changelog | Field guide CC BY-SA 4.0; not copied |
| S-TREND-TEMPLATE | https://solodesign.cc/blog/ai-design-slop-the-tells/ | 2026-06 | Small 3-arm experiment; written guidance sometimes worse than none; mechanical gate reduced failures but also flattened motion | Self-published experiment | Author sells a related kit; n small; not peer reviewed |
| S-IMPLEMENTATION | https://agentskills.io/specification ; https://agentskills.io/skill-creation/best-practices.md ; https://agentskills.io/client-implementation/adding-skills-support.md | Accessed 2026-11-30 | SKILL.md frontmatter constraints, progressive disclosure tiers, client discovery conventions | Official specification | Packaging guidance, not design guidance |

## Adjacent detector research (context only)

| Source | Date | Finding | Grade | Relevance |
|---|---|---|---|---|
| https://arxiv.org/abs/2507.18640 | Submitted 2025-05 | 287,000 image evaluations, 12,500+ participants, ~62% accuracy in distinguishing AI images — barely above chance | Empirical, adjacent | Supports caution about screenshot-based authorship claims |
| https://arxiv.org/abs/2401.03676 | ICSE-SEET 2024 | Five AI-code detectors performed poorly over 5,069 samples | Peer reviewed, adjacent | Supports caution about code-based authorship claims |
| https://www.newsguardtech.com/special-reports/leading-ai-image-detection-tools-mislead-online-users-often-declaring-authentic-content-fake/ | 2026-05 | Authentic images called AI 13.33% overall; one tool 40%; tools disagreed on 35/45 images | Empirical, adjacent | Detector disagreement and false accusations |

## Licensing notes

- Repository LICENSE is MIT (Copyright 2026 A-kio), inherited from the existing repository.
- Impeccable: Apache-2.0. Design Slop Cop: MIT. Anthropic frontend-design: Apache-2.0.
  Signs of AI Design: CC BY-SA 4.0. Hallmark and Taste Skill: MIT as stated by their READMEs.
  No code, rule text or assets from these projects were copied into this repository.
- Source summaries are short original paraphrases with URLs and access dates.
