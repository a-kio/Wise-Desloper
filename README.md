# Wise Desloper

Wise Desloper is a portable Agent Skill that prevents, detects and corrects generic
AI-generated UI patterns, low-quality design decisions, unnecessary decoration,
inconsistent visual systems and weak interaction design.

The installable skill is `skills/ui-wise-desloper/`. This repository is its development home.

## Quick start

Install into the shared `.agents/skills/` directory (Windows PowerShell):

```powershell
$src = "$env:TEMP\wise-desloper"
if (Test-Path $src) { Remove-Item -Recurse -Force $src }
git clone --depth 1 https://github.com/a-kio/Wise-Desloper.git $src
$dst = "$env:USERPROFILE\.agents\skills\ui-wise-desloper"
New-Item -ItemType Directory -Force (Split-Path $dst) | Out-Null
if (Test-Path $dst) { Remove-Item -Recurse -Force $dst }
Copy-Item -Recurse "$src\skills\ui-wise-desloper" $dst
```

macOS / Linux:

```bash
git clone --depth 1 https://github.com/a-kio/Wise-Desloper.git /tmp/wise-desloper
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/ui-wise-desloper
cp -R /tmp/wise-desloper/skills/ui-wise-desloper ~/.agents/skills/
```

Then send this prompt to your agent:

> Use the ui-wise-desloper skill to audit this interface without editing anything. Separate
> demonstrable defects from style signals, preserve my fonts, colors, component library, density
> and platform conventions, and tell me what you deliberately left unchanged.

For a scoped fix instead:

> Use ui-wise-desloper to polish this screen. Keep my palette, fonts, library and density. Fix
> real defects first, make only the changes I authorized, and verify what you actually rendered.

See `docs/installation.md` for agent-specific directories and notes.

## What it is not

- Not a theme, template, component library, rebranding system or design trend.
- Not an AI-authorship detector. Visual patterns are not proof of who wrote the code.
- Not a reason to replace a user's colors, fonts, libraries, framework or platform conventions.

The skill's goal is to make an interface the best version of its intended design, not to give
every product the same look.

## Why generic interfaces appear

Common defaults arise when tools make the same choices cheap: a familiar typeface, a purple
gradient, centered hero copy, equal feature cards, tinted icon squares, decorative badges and
promotional wording. These choices can be perfectly valid when they are requested or fit the
product. The problem is their use without a reason, especially when they hide real defects such
as weak hierarchy, low contrast, broken focus or fabricated data.

Wise Desloper checks intent, context and observable evidence before recommending a change.

## What it does

- Preserves explicit requirements, brand identity, existing tokens and chosen libraries.
- Separates defects from anti-patterns, style signals, platform violations, user-intent
  violations and implementation defects.
- Audits without editing when asked, and makes only scoped changes when authorized.
- Works across web, native desktop and mobile, dashboards, games, browser extensions, Electron,
  Tauri, Flutter, React Native, SwiftUI and Android.
- Loads detailed references only when needed, so small tasks stay cheap.
- Offers an optional read-only source scanner; it never edits files or uploads data.

## Install

Copy the directory `skills/ui-wise-desloper/` into your agent's supported skills directory.
The directory name must remain `ui-wise-desloper` because the Agent Skills specification
requires the skill name to match its folder. Do not install the whole development repository.

| Agent | Verified directories (see `docs/installation.md`) |
|---|---|
| Claude Code | `.claude/skills/` or `~/.claude/skills/` |
| OpenAI Codex | `.agents/skills/` or `~/.agents/skills/` |
| Cursor | `.agents/skills/`, `.cursor/skills/`, `~/.agents/skills/` |
| GitHub Copilot | `.github/skills/`, `.agents/skills/`, `~/.copilot/skills/` |
| Gemini CLI | `.gemini/skills/` or `~/.gemini/skills/` (`.agents/skills/` alias) |
| OpenCode | `.opencode/skills/`, `~/.config/opencode/skills/`, `.agents/skills/` |

Manual installation is copying one folder. No installer, account, subscription or network access
is required to use the instructions. The optional scanner needs Python 3.8+ and no packages.

## Use

Example prompts:

- "Use ui-wise-desloper to audit this app without editing anything."
- "Deslop the settings screens. Keep my fonts, colors and component library."
- "Apply ui-wise-desloper while I implement this mobile screen."
- "Review the other agent's UI changes for regressions and unnecessary restyling."
- "Check whether the purple gradient and pills here are intentional before changing them."

Modes: **prevent** while building, **audit** for read-only findings, **correct** for scoped
repairs, **review** for another agent's work. Redesign is only done when explicitly requested.

## Optional tooling

```powershell
python skills/ui-wise-desloper/scripts/audit.py path/to/project --format json
python skills/ui-wise-desloper/scripts/validate.py
python -B -m unittest discover -s tests
```

The scanner emits unreviewed candidate locations with catalog rule IDs, not verdicts or scores.
It cannot see rendered UI, user intent or computed styles. `validate.py` is a development check
for repository integrity, not a runtime requirement.

## How it works

The main `SKILL.md` holds the preservation contract, priority system, workflow and a reference
map. Reference files cover typography, color, layout, components, accessibility, platforms,
motion, copywriting, data interfaces and more. A structured rule catalog in
`skills/ui-wise-desloper/references/catalog/` gives each rule stable IDs, observable criteria,
problematic and acceptable contexts, corrective actions, severity, confidence, false positives,
platform scope, accessibility notes and sources.

A pattern is never sufficient evidence of poor design. Explicit user requirements rank above
all heuristics; accessibility conflicts are disclosed rather than silently resolved.

## Evaluation

`evals/cases/` contains behavioral cases across different visual identities and platforms,
including negative cases where suspicious-looking patterns are appropriate. `evals/results/`
records deterministic checks that were actually run and clearly marks agent behavior trials that
were not executed. See `evals/README.md` and `evals/rubrics/scoring.md`.

## Research and limitations

Sources, evidence grades and limitations are recorded in `research/` and in
`skills/ui-wise-desloper/references/sources.md`. Web-scale pattern measurements describe
prevalence, not authorship or quality. No peer-reviewed study supports identifying AI authorship
from screenshots or CSS. Platform guidance, accessibility standards, expert guidance and
anecdotal field reports are kept separate.

The skill cannot guarantee visual inspection when no rendering tools are available, cannot
establish accessibility conformance from static checks, and cannot decide a user's intent
without evidence. It reports these limits instead of inventing results.

## Contributing and license

See `CONTRIBUTING.md` for rule and reference maintenance, `SECURITY.md` for boundaries and
`research/methodology.md` for evidence standards. The repository is MIT licensed; see
`LICENSE`. Third-party sources are cited and were not copied.
