# Installation

## Manual installation (all agents)

1. Download or clone this repository.
2. Copy `skills/ui-wise-desloper/` into your agent's skills directory.
3. Keep the folder name `ui-wise-desloper` exactly. The Agent Skills specification requires the
   frontmatter `name` to match the directory name.
4. Restart the agent or reload skills if the client requires it.

The skill is usable offline after copying. No installer, account, network service or third-party
package is needed for the instructions. The optional Python scripts need Python 3.8 or newer.

## Verified documented paths

These paths are taken from first-party documentation accessed 2026-11-30. Support details vary by
client and version; verify against your client's current docs.

| Agent | Project-level | User-level | Notes |
|---|---|---|---|
| Claude Code | `.claude/skills/` | `~/.claude/skills/` | Claude Code states it follows the Agent Skills open standard; it also accepts extra fields that this portable skill does not use |
| OpenAI Codex | `.agents/skills/` (repo root and parents to git root) | `~/.agents/skills/` | Codex states skills build on the open standard; docs do not list `.codex/skills` currently |
| Cursor | `.agents/skills/`, `.cursor/skills/` | `~/.agents/skills/`, `~/.cursor/skills/` | Both documented surfaces read `.agents/skills/`; plugin and terminal surfaces have additional paths |
| GitHub Copilot | `.github/skills/`, `.claude/skills/`, `.agents/skills/` | `~/.copilot/skills/`, `~/.agents/skills/` | Supported locations vary by surface |
| Gemini CLI | `.gemini/skills/` or `.agents/skills/` | `~/.gemini/skills/` or `~/.agents/skills/` | Precedence: workspace above user; `.agents/skills/` wins within a tier |
| OpenCode | `.opencode/skills/`, `.claude/skills/`, `.agents/skills/` | `~/.config/opencode/skills/`, `~/.claude/skills/`, `~/.agents/skills/` | OpenCode accepts the fields but does not enforce all spec constraints; name is display-only |

## Validation

The official `skills-ref` validator is demonstration software, not a production tool. If you have
it installed, run `skills-ref validate skills/ui-wise-desloper`. This repository also provides a
dependency-free check: `python skills/ui-wise-desloper/scripts/validate.py`.

## Verifying activation

Use a prompt that triggers the skill, for example "Audit this interface with ui-wise-desloper
without editing." If your client reports the skill in its available-skills list but does not
activate it, check the folder name, frontmatter and client-specific skill settings. Do not add
client-only fields to the portable copy.
