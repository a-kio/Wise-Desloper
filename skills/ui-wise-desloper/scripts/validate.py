#!/usr/bin/env python3
"""Development-only integrity checks for the ui-wise-desloper repository.

Checks frontmatter, directory naming, relative Markdown links, rule catalog structure,
duplicate IDs, source-ID coverage, required files, accidental secrets and generated files.
Does not require third-party packages and never modifies files.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Dict, List, Optional, Tuple

ALLOWED_FIELDS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
REQUIRED_FIELDS = {
    "id", "name", "category", "type", "detection", "why", "problematic_contexts",
    "acceptable_contexts", "actions", "alternatives", "severity", "confidence",
    "false_positives", "platforms", "accessibility", "sources",
}
TYPES = {"defect", "anti-pattern", "style-signal", "platform-violation",
         "user-intent-violation", "implementation-defect"}
SEVERITIES = {"critical", "high", "medium", "low", "advisory"}
CONFIDENCES = {"high", "medium", "low"}
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
SOURCE_ROW_RE = re.compile(r"^\|\s*(S-[A-Z0-9-]+)\s*\|", re.M)
SECRET_RE = re.compile(
    r"gh[pousr]_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9]{24,}|AKIA[0-9A-Z]{16}|"
    r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----",
)
# Legacy name is assembled from fragments so the checker does not flag its own source.
FORBIDDEN_NAMES = ("un" + "slop",)


class Report:
    def __init__(self) -> None:
        self.issues: List[Dict[str, str]] = []

    def add(self, level: str, code: str, message: str, path: str = "") -> None:
        self.issues.append({"level": level, "code": code, "message": message, "path": path})

    @property
    def errors(self) -> List[Dict[str, str]]:
        return [i for i in self.issues if i["level"] == "error"]

    @property
    def warnings(self) -> List[Dict[str, str]]:
        return [i for i in self.issues if i["level"] == "warning"]


def parse_frontmatter(text: str) -> Tuple[Dict[str, object], str]:
    """Minimal parser for the simple frontmatter used by this skill."""
    if not text.startswith("---\n") and not text.startswith("---\r\n"):
        return {}, text
    lines = text.splitlines()
    end = None
    for index in range(1, len(lines)):
        if lines[index].strip() == "---":
            end = index
            break
    if end is None:
        return {}, text
    front: Dict[str, object] = {}
    i = 1
    while i < end:
        raw = lines[i]
        if not raw.strip() or raw.lstrip().startswith("#"):
            i += 1
            continue
        match = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", raw)
        if not match:
            i += 1
            continue
        key, value = match.group(1), match.group(2).strip()
        if value in (">", "|", ">-", "|-"):
            parts: List[str] = []
            i += 1
            while i < end and (lines[i].startswith(" ") or not lines[i].strip()):
                parts.append(lines[i].strip())
                i += 1
            front[key] = " ".join(p for p in parts if p)
            continue
        if value == "":
            nested: Dict[str, str] = {}
            i += 1
            while i < end and lines[i].startswith(" "):
                sub = re.match(r"^\s+([A-Za-z0-9_-]+):\s*(.*)$", lines[i])
                if sub:
                    nested[sub.group(1)] = sub.group(2).strip().strip('"\'')
                i += 1
            front[key] = nested
            continue
        front[key] = value.strip('"\'')
        i += 1
    return front, "\n".join(lines[end + 1:])


def check_frontmatter(skill_root: Path, report: Report) -> None:
    path = skill_root / "SKILL.md"
    if not path.is_file():
        report.add("error", "missing-skill", "SKILL.md is missing", str(path))
        return
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as exc:
        report.add("error", "unreadable-skill", str(exc), str(path))
        return
    front, body = parse_frontmatter(text)
    for key in ("name", "description"):
        if key not in front:
            report.add("error", "missing-field", f"frontmatter field {key} is missing", str(path))
    for key in front:
        if key not in ALLOWED_FIELDS:
            report.add("error", "unknown-field", f"unexpected frontmatter field: {key}", str(path))
    name = str(front.get("name", ""))
    if name and not NAME_RE.match(name):
        report.add("error", "invalid-name", f"name must be lowercase alphanumeric with hyphens: {name}", str(path))
    if name and name != skill_root.name:
        report.add("error", "name-dir-mismatch", f"name {name} does not match directory {skill_root.name}", str(path))
    description = str(front.get("description", ""))
    if description and not (1 <= len(description) <= 1024):
        report.add("error", "invalid-description", "description must be 1-1024 characters", str(path))
    if description and "Use when" not in description:
        report.add("warning", "activation-wording", "description should state when to use the skill", str(path))
    lines = len(body.splitlines())
    if lines > 500:
        report.add("warning", "long-skill", f"SKILL.md body has {lines} lines (target under 500)", str(path))


def check_links(root: Path, report: Report) -> None:
    for path in sorted(root.rglob("*.md")):
        if any(part in {".git", "node_modules"} for part in path.parts):
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError):
            continue
        for target in LINK_RE.findall(text):
            clean = target.strip().split("#", 1)[0].split("?", 1)[0]
            if not clean or clean.startswith(("http://", "https://", "mailto:", "tel:")):
                continue
            resolved = (path.parent / clean).resolve()
            if not resolved.exists():
                report.add("error", "broken-link", f"link target not found: {target}", str(path))


def check_catalog(skill_root: Path, report: Report) -> Tuple[List[str], List[str]]:
    catalog_dir = skill_root / "references" / "catalog"
    files = sorted(catalog_dir.glob("*.json")) if catalog_dir.is_dir() else []
    if not files:
        report.add("error", "no-catalog", "no catalog JSON files found", str(catalog_dir))
        return [], []
    seen: Dict[str, str] = {}
    source_ids: List[str] = []
    for path in files:
        try:
            rules = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            report.add("error", "invalid-json", f"{exc}", str(path))
            continue
        if not isinstance(rules, list):
            report.add("error", "invalid-catalog", "catalog file must contain an array", str(path))
            continue
        for rule in rules:
            if not isinstance(rule, dict):
                report.add("error", "invalid-rule", "rule must be an object", str(path))
                continue
            rid = str(rule.get("id", ""))
            if not rid:
                report.add("error", "missing-id", "rule has no id", str(path))
                continue
            if rid in seen:
                report.add("error", "duplicate-id", f"{rid} also defined in {seen[rid]}", str(path))
            else:
                seen[rid] = path.name
            for field in REQUIRED_FIELDS:
                if field not in rule or rule[field] in ("", [], None):
                    report.add("error", "missing-field", f"{rid} missing field {field}", str(path))
            if rule.get("type") not in TYPES:
                report.add("error", "invalid-type", f"{rid} has invalid type {rule.get('type')}", str(path))
            if rule.get("severity") not in SEVERITIES:
                report.add("error", "invalid-severity", f"{rid} has invalid severity", str(path))
            if rule.get("confidence") not in CONFIDENCES:
                report.add("error", "invalid-confidence", f"{rid} has invalid confidence", str(path))
            for field in ("problematic_contexts", "acceptable_contexts", "actions",
                          "alternatives", "false_positives", "platforms", "sources"):
                if field in rule and not isinstance(rule[field], list):
                    report.add("error", "invalid-list", f"{rid}.{field} must be an array", str(path))
            source_ids.extend(str(s) for s in rule.get("sources", []) if isinstance(s, str))
    return list(seen), source_ids


def check_sources(skill_root: Path, source_ids: List[str], report: Report) -> None:
    path = skill_root / "references" / "sources.md"
    if not path.is_file():
        report.add("error", "missing-sources", "sources.md is missing", str(path))
        return
    text = path.read_text(encoding="utf-8", errors="replace")
    defined = set(SOURCE_ROW_RE.findall(text))
    for sid in sorted(set(source_ids)):
        if sid not in defined:
            report.add("error", "undefined-source", f"source ID {sid} is not defined in sources.md", str(path))


def check_scripts(skill_root: Path, report: Report) -> None:
    scripts = skill_root / "scripts"
    for path in sorted(scripts.glob("*.py")):
        try:
            compile(path.read_text(encoding="utf-8"), str(path), "exec")
        except (OSError, SyntaxError) as exc:
            report.add("error", "syntax-error", str(exc), str(path))


def check_required_files(repo_root: Path, report: Report) -> None:
    required = ["README.md", "LICENSE", "CHANGELOG.md", "CONTRIBUTING.md", "SECURITY.md",
                "AGENTS.md", "skills/ui-wise-desloper/SKILL.md", "research/evidence-register.md",
                "evals/README.md"]
    for rel in required:
        if not (repo_root / rel).is_file():
            report.add("error", "missing-file", f"required file missing: {rel}", str(repo_root))


def check_hygiene(repo_root: Path, report: Report) -> None:
    for path in repo_root.rglob("*"):
        if not path.is_file() or ".git" in path.parts:
            continue
        rel = path.relative_to(repo_root).as_posix()
        if path.suffix == ".pyc" or "__pycache__" in path.parts:
            report.add("warning", "generated-file", f"generated artifact: {rel}", str(path))
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError, ValueError):
            continue
        lowered = text.lower()
        for forbidden in FORBIDDEN_NAMES:
            if forbidden in lowered:
                report.add("error", "forbidden-name", f"legacy name '{forbidden}' found", str(path))
        match = SECRET_RE.search(text)
        if match:
            report.add("error", "possible-secret", "possible credential-like string found", str(path))


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=None,
                        help="repository root (default: inferred from this script)")
    parser.add_argument("--json", action="store_true", help="emit JSON report")
    parser.add_argument("--strict", action="store_true", help="treat warnings as failures")
    args = parser.parse_args(argv)

    skill_root = Path(__file__).resolve().parents[1]
    repo_root = args.root.resolve() if args.root else skill_root.parents[1]
    report = Report()
    check_frontmatter(skill_root, report)
    check_links(skill_root, report)
    rule_ids, source_ids = check_catalog(skill_root, report)
    check_sources(skill_root, source_ids, report)
    check_scripts(skill_root, report)
    check_required_files(repo_root, report)
    check_hygiene(repo_root, report)

    result = {
        "skill_root": str(skill_root),
        "repo_root": str(repo_root),
        "rule_count": len(rule_ids),
        "errors": len(report.errors),
        "warnings": len(report.warnings),
        "issues": report.issues,
    }
    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        print(f"Validated {len(rule_ids)} rules: {len(report.errors)} errors, {len(report.warnings)} warnings")
        for issue in report.issues:
            print(f"{issue['level'].upper():7} {issue['code']:20} {issue['message']} [{issue['path']}]")
    fail = bool(report.errors) or (args.strict and bool(report.warnings))
    return 1 if fail else 0


if __name__ == "__main__":
    sys.exit(main())
