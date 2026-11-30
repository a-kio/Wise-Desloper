# False positives

The most serious failure is intervening when the interface is correct. Suspicion is not evidence.
Before changing anything, run the check below.

## Decision test

1. Did the user request or approve this pattern? → Keep it.
2. Is it part of the existing brand, token system, component library or reference? → Keep it.
3. Is it a platform convention or accessibility adaptation? → Keep it.
4. Is there a demonstrable defect: broken task, wrong semantics, insufficient contrast,
   misleading state, lost data or functional inconsistency? → Fix the defect, keep the style.
5. Is the pattern merely common, trendy or visually similar to generated interfaces? → Report
   as advisory only, or leave it alone if it is coherent.
6. Is evidence insufficient because you did not render the screen or state? → Mark unknown.

## Known legitimate patterns

| Pattern | Why it may be correct |
|---|---|
| Purple gradients / neon accents | Requested brand, gaming or entertainment identity |
| Inter, Roboto, Geist, Poppins | Requested font, platform system face, dense developer tool |
| Cream, terracotta, italic serif | Editorial/luxury brand or explicitly requested style |
| Brutalist borders or monochrome palette | Intentional art direction |
| Glassmorphism and backdrop blur | Native materials or requested layering with verified contrast |
| Pill buttons and large radii | Requested shape language or consumer product identity |
| Sidebar and bento grid | Complex information architecture or genuinely unequal metrics |
| Cards and badges | Independent objects, real status, categories or filter chips |
| Sparkle icon | Genuine AI feature with established iconography |
| All caps / wide tracking | Short brand labels or defined display typography |
| Dense desktop toolbars | Professional workflows where shortcuts and density matter |
| Long landing-page hero with large type | Marketing page where the headline is the content |
| Three equal cards | Three genuinely parallel items |
| Fake window chrome in an illustration | Clearly labeled mockup, not a claim about the host surface |

## Negative cases to look for

- A high scanner count on a component library demo or a theming showcase.
- A design system intentionally demonstrating many radii, gradients or states.
- A theme gallery, icon gallery or developer documentation page.
- A child's education app where bright colors and playful motion are the product.
- A game HUD where expressive typography supports genre and legibility.
- A localized page where text expansion looks uneven but is correct.
- A dashboard where dense rows are intentional and filters are available.

## Rules of restraint

- Preserve a coherent existing design without meaningful benefit: successful outcome.
- Do not remove useful cards, meaningful badges, requested effects or platform navigation.
- Do not replace expressive design with minimalism or a trendy editorial aesthetic.
- Do not break functionality while polishing appearance.
- Do not treat every visual similarity to generated interfaces as a defect.
- Do not infer AI authorship from screenshots, CSS or pattern counts.
