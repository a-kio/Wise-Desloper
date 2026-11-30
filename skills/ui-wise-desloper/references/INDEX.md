# Reference index

`SKILL.md` is the entry point. Load one or two files per decision; do not read the whole
repository by default. Every catalog rule is a candidate for review, never an automatic verdict.

## Operating documents

| File | Use when |
|---|---|
| `principles.md` | You need compact decision principles or a reminder of what quality means here |
| `user-intent.md` | Requirements conflict, intent is unclear, or you must decide what to preserve |
| `audit-workflow.md` | You are reporting findings without editing, or need the finding schema |
| `correction-workflow.md` | You are authorized to change an interface and need a safe repair sequence |
| `craft.md` | You are implementing hierarchy, alignment, tokens, content or motion changes |
| `design-tokens.md` | Tokens, semantic roles, themes or cross-platform style consistency are involved |
| `quality-rubric.md` | Comparative evaluation, regression checks or structured scoring is required |
| `false-positives.md` | A suspicious pattern may be intentional — always check before intervening |
| `verification.md` | You need concrete verification gates and reporting requirements |
| `trend-watch.md` | A pattern may be a temporary trend or you are maintaining the catalog |
| `sources.md` | You need provenance, evidence quality or limitations for a claim |

## Domain references

| File | Use when |
|---|---|
| `typography.md` | Type roles, scale, wrapping, contrast of text, font choices |
| `color-and-effects.md` | Gradients, shadows, translucency, contrast, dark themes |
| `layout-and-composition.md` | Hierarchy, grids, spacing, cards, alignment, density |
| `components.md` | Buttons, controls, states, affordances, dialogs |
| `iconography.md` | Icon meaning, consistency, libraries, decorative glyphs |
| `navigation.md` | Navigation structure, active states, back behavior, deep links |
| `copywriting.md` | Headings, labels, error messages, claims, voice |
| `imagery.md` | Photos, illustrations, screenshots, avatars, charts as media |
| `motion.md` | Transitions, feedback, reduced motion, performance |
| `forms-and-data.md` | Forms, validation, tables, charts, filters, empty states |
| `accessibility.md` | WCAG 2.2, keyboard, focus, contrast, semantics, AT, localization |
| `interaction-states.md` | Default/hover/focus/pressed/disabled/loading/error/offline states |
| `responsive-design.md` | Viewport/window ranges, text scaling, touch, safe areas, foldables |
| `platform-guidelines.md` | Web, iOS, Android, desktop, cross-platform, games, extensions, commerce |

## Structured rule catalog

`catalog/*.json` contains one array of rule objects per family. Each object has: `id`, `name`,
`category`, `type` (`defect`, `anti-pattern`, `style-signal`, `platform-violation`,
`user-intent-violation`, `implementation-defect`), `detection`, `why`, `problematic_contexts`,
`acceptable_contexts`, `actions`, `alternatives`, `severity`, `confidence`, `false_positives`,
`platforms`, `accessibility`, `sources`, and an optional `before_after` example.

| File | Family | ID prefix |
|---|---|---|
| `catalog/typography.json` | Typography | WD-T |
| `catalog/color-and-effects.json` | Color and visual effects | WD-C |
| `catalog/layout-and-composition.json` | Layout and composition | WD-L |
| `catalog/components.json` | Buttons and controls | WD-B |
| `catalog/iconography.json` | Iconography | WD-I |
| `catalog/surfaces-and-badges.json` | Cards, containers, badges | WD-S |
| `catalog/navigation.json` | Navigation | WD-N |
| `catalog/copywriting.json` | Copywriting | WD-W |
| `catalog/imagery.json` | Imagery and illustration | WD-M |
| `catalog/motion.json` | Motion | WD-A |
| `catalog/forms-and-data.json` | Forms and data interfaces | WD-F |
| `catalog/accessibility.json` | Accessibility and interaction | WD-X |
| `catalog/responsive.json` | Responsive and adaptive design | WD-R |
| `catalog/platform-violations.json` | Platform conventions | WD-P |
| `catalog/user-intent.json` | User-intent violations | WD-U |
| `catalog/implementation.json` | Implementation defects | WD-Z |

Source IDs such as `S-WCAG22` are defined in `sources.md`. The development repository also
contains `research/evidence-register.md` with fuller provenance. The installable skill does not
require that repository.

## Assets

`assets/design-intent.md` captures the contract before work begins. `assets/audit-report.md`
is the detailed reporting format. Neither must be added to the user's project.
