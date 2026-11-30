#!/usr/bin/env python3
"""Optional read-only source triage for ui-wise-desloper.

This is a heuristic scanner, not a design-quality or AI-authorship detector.
Every result is an unreviewed candidate location for a human or agent to inspect.
It never edits files, uses the network, or imports third-party packages.
"""
from __future__ import annotations

import argparse
import fnmatch
import json
import os
import re
import sys
from pathlib import Path
from typing import Dict, List, Optional, Pattern

VERSION = "1.0.0"
TOOL = "ui-wise-desloper-source-triage"

# Line-level rules. Each finding is a candidate, never a verdict.
LINE_RULES: Dict[str, Dict] = {
    "gradient-declaration": {
        "pattern": r"\b(?:linear|radial|conic)-gradient\s*\(|\bbg-gradient-(?:to-|linear|radial|conic)[\w-]*",
        "ids": ["WD-C001", "WD-C005", "WD-C007"],
        "note": "Inspect whether the gradient has a requested or semantic role.",
    },
    "backdrop-blur": {
        "pattern": r"\bbackdrop-filter\s*:|\bbackdrop-blur(?:-[\w\[\]-]+)?\b",
        "ids": ["WD-C012", "WD-C013"],
        "note": "Inspect layering purpose and text contrast on real backdrops.",
    },
    "infinite-animation": {
        "pattern": r"\banimation[^;\n]*\binfinite\b|\banimate-(?:pulse|bounce|ping|spin|float)\b",
        "ids": ["WD-A004", "WD-A011"],
        "note": "Inspect purpose, reduced-motion handling and battery cost.",
    },
    "placeholder-link": {
        "pattern": r"""\bhref\s*=\s*["']#["']""",
        "ids": ["WD-B012"],
        "note": "Verify the target; may be an intentional in-page anchor.",
    },
    "placeholder-content": {
        "pattern": r"\blorem ipsum\b|\bTODO:?\s*(?:image|copy|text|content)\b",
        "ids": ["WD-Z015"],
        "note": "Verify this is not shipped as real content.",
    },
    "focus-reset": {
        "pattern": r"\boutline\s*:\s*(?:none|0)(?:\s|;|$)|\boutline-none\b|\bfocus:outline-none\b",
        "ids": ["WD-X002"],
        "note": "Check for an equivalent visible focus indicator.",
    },
    "decorative-glyph-import": {
        "pattern": r"\b(?:Sparkles|Rocket|Zap)\b",
        "ids": ["WD-I001", "WD-I003"],
        "note": "Imports alone are not findings; inspect the rendered usage.",
    },
    "marketing-copy": {
        "pattern": r"\b(?:seamless|effortless|revolutionary|supercharge|unlock|elevate|game[- ]chang(?:er|ing)|next[- ]level)\b",
        "ids": ["WD-W001", "WD-W007"],
        "note": "Contextual signal only; brand voice and quoted copy are valid.",
    },
    "tiny-font-size": {
        "pattern": r"\bfont-size\s*:\s*(?:[0-9](?:\.\d+)?|10(?:\.\d+)?)px\b|\btext-\[(?:[0-9]|10(?:\.\d+)?)px\]",
        "ids": ["WD-T011", "WD-T016"],
        "note": "Measure actual contrast and supported text scaling before acting.",
    },
    "missing-img-alt": {
        "pattern": r"<img\b(?![^>]*\balt\s*=)",
        "ids": ["WD-X009"],
        "note": "Decorative images may use alt=''; confirm meaning in context.",
    },
    "inline-style": {
        "pattern": r"\bstyle\s*=\s*(?:\{\{|[\"'])",
        "ids": ["WD-Z003"],
        "note": "Dynamic values can be legitimate; repeated static styles are not.",
    },
}

# File-level rules evaluated once per file.
FILE_RULES = ("repeated-shadows", "inconsistent-radius", "reduced-motion-missing", "placeholder-only-input")

EXTENSIONS = {
    ".css", ".scss", ".less", ".html", ".htm", ".js", ".jsx", ".ts", ".tsx",
    ".vue", ".svelte", ".swift", ".kt", ".kts", ".dart", ".xaml", ".axaml",
}
SKIP_DIRS = {
    ".git", ".hg", ".svn", "node_modules", "dist", "build", "out", "vendor",
    ".next", ".nuxt", ".venv", "venv", "coverage", "target", "Pods",
    "DerivedData", "__pycache__", ".cache", ".idea", ".vscode",
}
COMPILED: Dict[str, Pattern[str]] = {k: re.compile(v["pattern"], re.I) for k, v in LINE_RULES.items()}
SHADOW_RE = re.compile(r"\bbox-shadow\s*:", re.I)
RADIUS_RE = re.compile(r"\bborder-radius\s*:\s*([0-9.]+)(?:px|rem|em)?", re.I)
KEYFRAME_RE = re.compile(r"@keyframes\b|\banimation\s*:|\banimate-", re.I)
REDUCED_RE = re.compile(r"prefers-reduced-motion|accessibilityReduceMotion|\.accessibility(?:Hidden|Label)", re.I)
INPUT_RE = re.compile(r"<input\b[^>]*\bplaceholder\s*=", re.I)
LABEL_RE = re.compile(r"<label\b|\baria-label\b|\bLabel\s*\(", re.I)

LIMITATIONS = (
    "Heuristic source scan only. No rendered UI, user intent, computed styles, "
    "assistive-technology check, framework awareness beyond common syntax, or "
    "AI-authorship inference. Comments, fixtures, generated files and intentional "
    "styles can match. Findings are unreviewed candidates, not defects or scores."
)


def _relative(path: Path, root: Path) -> str:
    return path.relative_to(root).as_posix()


def _excluded(rel: str, patterns: List[str]) -> bool:
    return any(fnmatch.fnmatch(rel, p) or fnmatch.fnmatch(rel.split("/")[-1], p) for p in patterns)


def _candidate(path: Path, root: Path, rule: str, catalog_ids: List[str], note: str,
               line: Optional[int] = None, evidence: str = "") -> Dict:
    finding = {
        "file": _relative(path, root),
        "rule": rule,
        "catalog_ids": catalog_ids,
        "classification": "candidate",
        "review_state": "unreviewed",
        "note": note,
    }
    if line is not None:
        finding["line"] = line
    if evidence:
        finding["evidence"] = evidence[:160]
    return finding


def scan(root: Path, excludes: Optional[List[str]] = None, max_bytes: int = 512_000,
         limit: int = 500) -> Dict:
    """Read-only scan. Returns a JSON-serializable report."""
    excludes = excludes or []
    findings: List[Dict] = []
    skipped = {"unreadable": 0, "large": 0, "binary": 0, "excluded": 0}
    file_count = 0
    truncated = False

    for directory, dirs, files in os.walk(root, followlinks=False):
        dirs[:] = sorted(
            d for d in dirs
            if d not in SKIP_DIRS and not d.startswith(".")
            and not (Path(directory) / d).is_symlink()
        )
        for name in sorted(files):
            path = Path(directory) / name
            rel = _relative(path, root)
            if _excluded(rel, excludes):
                skipped["excluded"] += 1
                continue
            if path.suffix.lower() not in EXTENSIONS or path.is_symlink():
                continue
            if name.endswith((".min.js", ".min.css", ".d.ts", ".generated.js")):
                skipped["excluded"] += 1
                continue
            try:
                if path.stat().st_size > max_bytes:
                    skipped["large"] += 1
                    continue
                text = path.read_text(encoding="utf-8")
            except (OSError, UnicodeError, ValueError):
                skipped["unreadable"] += 1
                continue
            file_count += 1
            lines = text.splitlines()

            for number, line in enumerate(lines, 1):
                for rule_name, config in LINE_RULES.items():
                    match = COMPILED[rule_name].search(line)
                    if match:
                        if len(findings) >= limit:
                            truncated = True
                            break
                        findings.append(_candidate(
                            path, root, rule_name, config["ids"], config["note"],
                            number, match.group(0).strip(),
                        ))
                if truncated:
                    break
            if truncated:
                break

            shadow_count = len(SHADOW_RE.findall(text))
            if shadow_count >= 5 and len(findings) < limit:
                findings.append(_candidate(path, root, "repeated-shadows",
                                           ["WD-C015", "WD-C016"],
                                           f"{shadow_count} box-shadow declarations; check elevation tokens."))
            radii = set(RADIUS_RE.findall(text))
            if len(radii) >= 4 and len(findings) < limit:
                findings.append(_candidate(path, root, "inconsistent-radius",
                                           ["WD-Z001", "WD-S002"],
                                           f"{len(radii)} distinct radius values; check the project scale."))
            if KEYFRAME_RE.search(text) and not REDUCED_RE.search(text) and len(findings) < limit:
                findings.append(_candidate(path, root, "reduced-motion-missing",
                                           ["WD-A011"],
                                           "Animation syntax found with no reduced-motion reference."))
            inputs = len(INPUT_RE.findall(text))
            if inputs and not LABEL_RE.search(text) and len(findings) < limit:
                findings.append(_candidate(path, root, "placeholder-only-input",
                                           ["WD-F002", "WD-W014"],
                                           f"{inputs} placeholder-bearing input(s) with no label pattern found."))
            if len(findings) >= limit:
                truncated = True
                break
        if truncated:
            break

    return {
        "tool": TOOL,
        "version": VERSION,
        "scope": str(root),
        "generated_by": "heuristic_regex_scan",
        "classification_policy": {
            "candidate": True,
            "confirmed": False,
            "review_required": True,
        },
        "rules_scanned": {
            **{k: {"catalog_ids": v["ids"], "kind": "line"} for k, v in LINE_RULES.items()},
            **{k: {"catalog_ids": ids, "kind": "file"} for k, ids in {
                "repeated-shadows": ["WD-C015", "WD-C016"],
                "inconsistent-radius": ["WD-Z001", "WD-S002"],
                "reduced-motion-missing": ["WD-A011"],
                "placeholder-only-input": ["WD-F002", "WD-W014"],
            }.items()},
        },
        "files_scanned": file_count,
        "skipped": skipped,
        "findings": findings,
        "truncated": truncated,
        "limitations": LIMITATIONS,
    }


def _print_text(report: Dict) -> None:
    print(f"{report['tool']} {report['version']} — candidates only, not verdicts")
    print(f"scope: {report['scope']} | files: {report['files_scanned']} | findings: {len(report['findings'])}")
    for f in report["findings"]:
        loc = f"{f['file']}:{f.get('line', '-')}"
        print(f"{loc:48} {f['rule']:24} {','.join(f['catalog_ids'])} | {f['note']}")
    if report["truncated"]:
        print("Output truncated; narrow the scope or raise --limit.")
    print("Limitations:", report["limitations"])


def main(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("project", nargs="?", type=Path, help="existing project directory (read-only)")
    parser.add_argument("--format", choices=("json", "text"), default="json", help="output format")
    parser.add_argument("--exclude", default="", help="comma-separated relative glob patterns or names to skip")
    parser.add_argument("--max-bytes", type=int, default=512_000, help="skip files larger than this (default 512000)")
    parser.add_argument("--limit", type=int, default=500, help="maximum findings (default 500)")
    parser.add_argument("--list-rules", action="store_true", help="print rule metadata and exit")
    args = parser.parse_args(argv)

    if args.list_rules:
        print(json.dumps({
            "line_rules": {k: {"catalog_ids": v["ids"], "pattern": v["pattern"], "note": v["note"]}
                           for k, v in LINE_RULES.items()},
            "file_rules": list(FILE_RULES),
            "limitations": LIMITATIONS,
        }, indent=2))
        return 0

    if args.project is None:
        parser.error("PROJECT is required unless --list-rules is used")
    root = args.project
    if not root.is_dir():
        parser.error("PROJECT must be an existing directory")
    if args.max_bytes < 1 or args.limit < 1:
        parser.error("--max-bytes and --limit must be positive integers")

    excludes = [p.strip() for p in args.exclude.split(",") if p.strip()]
    report = scan(root.resolve(), excludes, args.max_bytes, args.limit)
    if args.format == "json":
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        _print_text(report)
    return 0


if __name__ == "__main__":
    sys.exit(main())
