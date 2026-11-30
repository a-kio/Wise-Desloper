# Contributing

Contributions should improve the agent's ability to make correct, contextual decisions.
Do not add rules or files merely to make the repository look comprehensive.

## Before contributing

- Read `skills/ui-wise-desloper/SKILL.md`, `references/principles.md` and
  `research/methodology.md`.
- Check whether an existing rule already covers the issue. Prefer revising a rule to adding one.
- Verify that the change does not prescribe a font, palette, component library, layout or
  animation style.

## Adding or revising a rule

Every catalog rule must include all required fields defined in `references/INDEX.md`, with:

- an observable detection criterion, not a suspicion;
- problematic and acceptable contexts;
- at least one corrective action and one context-dependent alternative;
- severity and confidence set independently;
- explicit false positives and platform scope;
- accessibility considerations and at least one defined source ID;
- a before/after example where it clarifies the rule.

Add a positive case and a negative case to `evals/cases/` for any new rule. Record source URL,
access date and evidence grade in `research/evidence-register.md` and `references/sources.md`.

## Changing references

Keep the main skill concise. Put detail in the relevant reference file and update the reference
map in `SKILL.md` and `references/INDEX.md`. Avoid duplicating the same instruction in several
files. Use stable rule IDs in prose so agents can find the catalog entry.

## Changing scripts

The scanner is intentionally small and read-only. New checks need a demonstrated problem,
documented limitations and unit tests covering matches, false positives, skipped paths and
read-only behavior. Never let a scanner result trigger automatic edits.

## Checks

```powershell
python -B -m unittest discover -s tests
python skills/ui-wise-desloper/scripts/validate.py --strict
python skills/ui-wise-desloper/scripts/audit.py evals/fixtures --format json
```

CI runs the validator and unit tests on changes. Do not commit generated files, credentials or
large fixtures. Use the issue tracker for proposals before large structural changes.

## Licensing

Contributions are accepted under the repository's MIT license. Cite external sources; do not
copy third-party skill files, proprietary assets or paywalled text.
