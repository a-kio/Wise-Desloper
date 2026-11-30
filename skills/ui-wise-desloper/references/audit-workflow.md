# Audit workflow

Audits are read-only. Produce evidence and prioritized recommendations; do not edit project
files unless the user separately authorizes corrections.

## 1. Define the review frame

- State the product, scope, platforms, viewport/window sizes, themes and task flows in scope.
- Record locked requirements from the user and existing design system before looking for patterns.
- Decide which screens and states are representative: primary task, settings/form, data view,
  error/empty/loading state and at least one narrow and one wide size.

## 2. Collect evidence

- Prefer a rendered application or supplied screenshots at equivalent states. Capture or note
  viewport, theme, content fixture and interaction state for each observation.
- Inspect source for tokens, component variants, semantics and repeated structures where useful.
- Use browser automation or native inspection tools only when available and authorized.
- If you cannot render, label findings `source-only` or `screenshot-only` and list unavailable
  runtime checks. Never describe a visual inspection that did not occur.

## 3. Identify findings

For each candidate:

1. Find the matching catalog rule ID and type. If no rule fits, describe the issue directly.
2. Write an observable criterion: what is visible or measurable, not what you suspect.
3. Check the rule's `acceptable_contexts` and `false_positives` before classifying.
4. Classify as `DEFECT`, `DEFAULT`, `INTENTIONAL` or `UNKNOWN`.
5. Assess severity independently of confidence.

## 4. Finding schema

| Field | Content |
|---|---|
| Rule ID | Catalog ID, or `LOCAL-n` if uncatalogued |
| Location | Screen, component and source location if available |
| Evidence | Observable fact; screenshot reference or code location |
| Classification | DEFECT / DEFAULT / INTENTIONAL / UNKNOWN |
| Severity | P0 blocked/unsafe/deceptive; P1 major usability/access/function; P2 system/visual quality; P3 polish |
| Confidence | High / medium / low — strength of evidence, not importance |
| Impact | Who is affected and how the task suffers |
| Context | Why the pattern is or is not justified here; user-intent considerations |
| Action | Smallest sufficient correction, with context-dependent alternatives |
| Verification | How to confirm the fix; current status: pass / fail / not run / not applicable |

## 5. Severity and confidence

- **P0:** prevents essential function, serious accessibility barrier, destructive or deceptive behavior.
- **P1:** significantly damages a core task, readability or consistency.
- **P2:** noticeable visual/system quality issue without blocking a task.
- **P3:** local polish or subjective refinement.
- **Advisory:** trend-related judgment call; report only with context.

A visually suspicious pattern with weak evidence stays low confidence and is not promoted to P0.
Never use aggregate visual-pattern counts as a quality score or an AI-authorship score.

## 6. Report

- Lead with blocking and high-impact findings; group repeated instances.
- Distinguish confirmed defects from candidates and from intentional choices you recommend keeping.
- State preserved constraints and any conflict that needs user input.
- Include verification status and limitations. If no changes are warranted, say so clearly.
- Attach `assets/audit-report.md` for a detailed record when requested.
