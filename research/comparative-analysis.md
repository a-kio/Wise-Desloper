# Comparative analysis of related systems

Reviewed 2026-11-30. Descriptions are brief paraphrases from public READMEs and documentation.
No code, rule text or assets were copied. Star counts and rule counts are snapshots and are not
used as evidence of effectiveness.

| System | License | Approach | Imposes a visual identity? | What this project takes / avoids |
|---|---|---|---|---|
| Impeccable (Paul Bakaus) | Apache-2.0 | Slash commands, project `DESIGN.md`, deterministic detector, CI/SARIF, browser extension; catalog of visual directions | No single identity; checks against the project's own design file | Takes the idea of project-local design context and deterministic triage; avoids copying its rules or command set |
| Design Slop Cop (Adrian Krebs) | MIT | Headless-browser DOM/computed-style scan of 14 patterns; labeled corpus and precision/recall script | No; detection only | Takes the caution that pattern counts are not authorship proof; avoids treating its score as quality |
| Anthropic frontend-design skill | Apache-2.0 | Process guidance: understand subject, build token system, review plan before coding, self-critique | Anti-default process, but brief wins | Takes pre-coding intent review; avoids its specific trait list as a universal prohibition |
| Hallmark | MIT | 50 bundled themes/materials, tiered gates, rendering checks and reviewer subagent | Yes, through a theme catalog | Avoided: a bundled aesthetic catalog would conflict with the core mission |
| Taste Skill | MIT | Business-category classification, deals palettes/font pairings and hero layouts, browser checks and gate | Moderately, through category-based libraries | Avoided: prescribed palettes/fonts/hero templates |
| Signs of AI Design | CC BY-SA 4.0 | Field guide with reliability and status labels, false positives, refreshable rules file | No | Takes the reliability/status labeling and refresh process; no text copied due to license |
| Solo Design Studio build-frontend (commercial) | Proprietary | 50-rule detector, three-arm self-evaluation, self-correction pass | No | Takes the evaluation design idea (with/without skill, mechanical gate) and its warning that blunt rules flatten motion |
| ui-wise-desloper (this project) | MIT | Preservation contract, six rule types, 200+ contextual rules, four modes, platform references, optional read-only scanner, rubric and eval suite | No. No theme, font, palette, component set or layout is bundled | Differentiator: intent preservation and false-positive handling are first-class; severity and confidence are separate; no authorship claims |

## Findings from the comparison

1. The ecosystem converges on similar observed patterns (fonts, gradients, cards, copy), but
   tools differ sharply in whether they prescribe replacements. Aesthetic catalogs are effective
   at producing variety but risk becoming their own defaults.
2. Deterministic detection is useful for triage, not verdicts. Design Slop Cop reports an
   estimated 5–10% false-positive rate and no authorship ground truth; the commercial study
   found cases where detector scores improved while judged design worsened.
3. Project-local context (Impeccable's `DESIGN.md`, this project's design-intent profile) is the
   strongest shared mechanism for preserving identity.
4. Explicit false-positive documentation and per-rule acceptable contexts are uncommon. This
   project makes them mandatory fields in the rule schema.
5. No compared system is an AI-authorship detector in the scientific sense. Claims of detection
   should be framed as pattern-load or craft feedback.

## Design consequences for this skill

- Keep the core self-contained; references are loaded on demand.
- Ship no bundled visual choices. Every rule must offer multiple context-dependent alternatives.
- Keep the scanner small, read-only and honest about what regex can and cannot see.
- Test deliberately styled interfaces that match "suspicious" patterns; preserving them is success.
- Maintain a trend file so a temporary convention does not become a permanent rule.
