# Quality rubric

Use this rubric for comparative evaluation and regression detection, not to claim that a design
was made by AI or to reduce taste to a number. Every deduction needs evidence. Unverified areas
must be marked unknown, not passed.

## Dimensions

1. Preservation of explicit user intent.
2. Product appropriateness.
3. Visual hierarchy and task priority.
4. Typography: roles, measure, leading, wrapping, contrast.
5. Layout and composition: grouping, structure, alignment.
6. Optical alignment and consistent edges.
7. Spacing and density appropriateness.
8. Color coherence and semantic roles.
9. Component consistency.
10. Iconography meaning and consistency.
11. Content clarity and accuracy.
12. Interaction quality and affordances.
13. Platform appropriateness.
14. Responsive and adaptive behavior.
15. Accessibility.
16. Information density effectiveness.
17. Functional completeness and state coverage.
18. Implementation maintainability.
19. Originality of appropriate decisions.
20. Absence of unnecessary decoration.

## Scoring guidance

- Score each dimension as `pass`, `concern`, `fail`, or `not verified`; optionally add a 0–3
  rating for comparative trials. Do not average away a fail.
- A single P0/P1 accessibility or functional fail caps the overall result regardless of visual
  scores.
- `not verified` is not a pass. State what evidence is missing.
- Compare against the baseline and against the design contract, not against a universal ideal.
- Do not compute an aggregate "AI-likeness" score. Pattern counts are not quality scores.

## Evidence requirements

| Dimension | Minimum evidence |
|---|---|
| User intent | Written requirements and before/after preservation check |
| Visual hierarchy | Rendered screenshot or recording of representative screens |
| Typography | Rendered sizes at supported scaling and long content |
| Layout / alignment | Screens at multiple widths with real data |
| Color / contrast | Measured ratios on rendered composites and themes |
| Components / states | Interaction checks for each relevant state |
| Accessibility | Keyboard/AT checks and criterion mapping; automated scan alone is insufficient |
| Function | Task completion and regression tests |
| Maintainability | Diff review, token/component usage, dependency check |

## Reporting template

```text
Product / identity: ...
Contract preserved: yes / partial / no — evidence: ...
Dimension: pass / concern / fail / not verified — evidence: ...
Blocking findings: rule ID, severity, status
Regression checks: pass / fail / not run
Remaining limitations: ...
```

Use results to refine instructions, references and tools. Do not reward a run merely for
removing common visual patterns; reward correct decisions in different visual identities.
