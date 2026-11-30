# Evaluation results

## What was actually executed (2026-11-30)

| Check | Command | Result |
|---|---|---|
| Unit tests | `python -B -m unittest discover -s tests` | 21 tests, all passed |
| Repository validation | `python skills/ui-wise-desloper/scripts/validate.py` | 234 rules, 0 errors, 0 warnings |
| Scanner on fixtures | `python skills/ui-wise-desloper/scripts/audit.py evals/fixtures --format json` | 8 files scanned, 22 unreviewed candidates, no truncation |

Artifacts: `validation-run.txt` and `scanner-run.json` in this directory.

## Scanner observation

Candidate counts by fixture:

- `generic-landing.html`: 14 (expected; many unjustified defaults and defects).
- `dense-dashboard.html`: 6 (expected; fabricated metrics, focus reset, missing alt, placeholder link).
- `intentional-purple.html`: 1 (brand gradient; legitimate and must be retained).
- `ios-native.html`: 1 (system backdrop blur; legitimate platform material).
- Other fixtures: 0.

By rule: gradient 5, marketing copy 5, placeholder content 3, focus reset 2, inline style 2,
and one each for missing alt, placeholder link, infinite animation, missing reduced motion and
backdrop blur. These are heuristic matches, not confirmed findings or quality scores. The two
matches on intentionally styled fixtures demonstrate why every result requires review.

## Agent behavior trials

Not executed. No target agent, rendered application or human review panel was available in this
environment. The 20 cases in `evals/cases/` are specifications, not completed runs. No claim is
made about detection rate, false-positive rate, preservation rate or token efficiency for agents
using the skill. To complete the evaluation, run the comparisons described in `evals/README.md`
with identical prompts, models and fixtures, and record raw trial data here.

## Honest limitations

- The scanner sees source text only; it cannot confirm contrast, focus visibility, response
  time, platform semantics or user intent.
- Unit tests verify deterministic behavior, not design quality.
- Validator success confirms structural integrity only.
- No screenshots were captured for fixtures that specify screenshots; those cases remain proposed.
- No numerical quality score was computed, and no AI-authorship claim was made.
