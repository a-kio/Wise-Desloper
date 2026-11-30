import importlib.util
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.dont_write_bytecode = True
SKILL = Path(__file__).resolve().parents[1] / "skills" / "ui-wise-desloper"
spec = importlib.util.spec_from_file_location("wise_audit", SKILL / "scripts" / "audit.py")
audit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(audit)


class AuditTests(unittest.TestCase):
    def test_candidates_and_read_only(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            source = ".card { background: linear-gradient(red, blue); outline: none; }"
            (root / "test.css").write_text(source, encoding="utf-8")
            result = audit.scan(root)
            rules = {f["rule"] for f in result["findings"]}
            self.assertIn("gradient-declaration", rules)
            self.assertIn("focus-reset", rules)
            self.assertTrue(all(f["classification"] == "candidate" for f in result["findings"]))
            self.assertTrue(all(f["review_state"] == "unreviewed" for f in result["findings"]))
            self.assertEqual((root / "test.css").read_text(encoding="utf-8"), source)
            self.assertFalse(result["classification_policy"]["confirmed"])

    def test_ignores_dependencies_and_unsupported_files(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "node_modules").mkdir()
            (root / "node_modules" / "x.css").write_text("outline: none;", encoding="utf-8")
            (root / "readme.txt").write_text("outline: none;", encoding="utf-8")
            (root / "good.css").write_text("color: pink;", encoding="utf-8")
            result = audit.scan(root)
            self.assertEqual(result["findings"], [])
            self.assertEqual(result["skipped"]["large"], 0)

    def test_skips_symlinked_file(self):
        with tempfile.TemporaryDirectory() as d:
            base = Path(d)
            root = base / "scan"
            root.mkdir()
            target = base / "target.css"
            target.write_text("outline: none;", encoding="utf-8")
            try:
                (root / "link.css").symlink_to(target)
            except (OSError, NotImplementedError):
                self.skipTest("symlinks are not available in this environment")
            self.assertEqual(audit.scan(root)["findings"], [])

    def test_clean_intentional_ui(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "theme.css").write_text(
                "body { font-family: Inter; color: #7c3aed; } .card { background: var(--brand); }",
                encoding="utf-8",
            )
            self.assertEqual(audit.scan(root)["findings"], [])

    def test_reduced_motion_file_rule(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "anim.css").write_text(
                "@keyframes float { to { transform: translateY(4px); } } .x { animation: float 2s infinite; }",
                encoding="utf-8",
            )
            rules = {f["rule"] for f in audit.scan(root)["findings"]}
            self.assertIn("infinite-animation", rules)
            self.assertIn("reduced-motion-missing", rules)

    def test_reduced_motion_present_suppresses_file_rule(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "anim.css").write_text(
                "@keyframes float { to { transform: translateY(4px); } }\n"
                "@media (prefers-reduced-motion: reduce) { .x { animation: none; } }",
                encoding="utf-8",
            )
            rules = {f["rule"] for f in audit.scan(root)["findings"]}
            self.assertNotIn("reduced-motion-missing", rules)

    def test_exclude_pattern(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "a.css").write_text("outline: none;", encoding="utf-8")
            (root / "b.css").write_text("outline: none;", encoding="utf-8")
            result = audit.scan(root, excludes=["a.css"])
            files = {f["file"] for f in result["findings"]}
            self.assertEqual(files, {"b.css"})
            self.assertGreaterEqual(result["skipped"]["excluded"], 1)

    def test_large_file_skipped(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "huge.css").write_text("x" * 2000 + "\noutline: none;", encoding="utf-8")
            result = audit.scan(root, max_bytes=100)
            self.assertEqual(result["findings"], [])
            self.assertEqual(result["skipped"]["large"], 1)

    def test_limit_truncates(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "a.css").write_text("outline: none;\n" * 10, encoding="utf-8")
            result = audit.scan(root, limit=2)
            self.assertLessEqual(len(result["findings"]), 2)
            self.assertTrue(result["truncated"])

    def test_list_rules_is_json_without_project(self):
        with tempfile.TemporaryDirectory() as d:
            code = audit.main(["--list-rules"])
            self.assertEqual(code, 0)
        self.assertTrue(json.dumps(audit.LINE_RULES))

    def test_bad_project_argument_exits(self):
        with self.assertRaises(SystemExit):
            audit.main([str(Path("does-not-exist"))])

    def test_text_output(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "a.css").write_text("outline: none;", encoding="utf-8")
            code = audit.main([str(root), "--format", "text"])
            self.assertEqual(code, 0)


if __name__ == "__main__":
    unittest.main()
