# Evaluation framework

The skill is treated as an engineering product. Evaluations measure whether an agent preserves
intent, finds real defects and improves different products in different ways.

## Case structure

Each file in `cases/` specifies: user requirements, design context, fixture or screenshot,
characteristics to preserve, known defects, expected findings, acceptable improvements,
prohibited changes, verification criteria and scoring notes. Cases include positive and negative
(false-positive) examples.

## Conditions to compare

1. Agent without the skill.
2. Agent with only `SKILL.md`.
3. Agent with `SKILL.md` plus relevant references.
4. Agent with the skill plus the optional scanner.
5. Alternative open-source design skill, if permitted and practical.

Keep task, model, tools and fixtures identical. Run multiple trials where possible. Record diffs,
constraint adherence, accessibility checks, runtime claims and token/time cost.

## Scoring

Use `rubrics/scoring.md`. Do not reward pattern removal alone. Reject any run that changes a
locked requirement, breaks a core flow, introduces fake content or fabricates testing. A high
visual score never cancels a functional or access regression.

## What has actually been run

See `results/README.md`. Deterministic checks (scanner, validator, unit tests) were run locally.
Agent behavior trials requiring target agents and rendered applications are specified but were
not executed in this environment; they are not reported as passes.

## Running deterministic checks

```powershell
python -B -m unittest discover -s tests
python skills/ui-wise-desloper/scripts/validate.py
python skills/ui-wise-desloper/scripts/audit.py evals/fixtures --format json
```

Scanner output is a candidate list for review, not an evaluation verdict.
