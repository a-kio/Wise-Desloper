import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.dont_write_bytecode = True
REPO = Path(__file__).resolve().parents[1]
SKILL = REPO / "skills" / "ui-wise-desloper"
spec = importlib.util.spec_from_file_location("wise_validate", SKILL / "scripts" / "validate.py")
validate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validate)


class ValidateTests(unittest.TestCase):
    def test_frontmatter_parser(self):
        text = (
            "---\nname: ui-wise-desloper\ndescription: >\n  Prevents generic UI.\n  Use when auditing.\n"
            "metadata:\n  version: \"1.0.0\"\n---\nbody\n"
        )
        front, body = validate.parse_frontmatter(text)
        self.assertEqual(front["name"], "ui-wise-desloper")
        self.assertIn("Use when auditing", front["description"])
        self.assertEqual(front["metadata"]["version"], "1.0.0")
        self.assertEqual(body.strip(), "body")

    def test_real_skill_frontmatter_valid(self):
        report = validate.Report()
        validate.check_frontmatter(SKILL, report)
        self.assertEqual(report.errors, [])

    def test_name_directory_mismatch_detected(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d) / "wrong-name"
            root.mkdir()
            (root / "SKILL.md").write_text(
                "---\nname: ui-wise-desloper\ndescription: Use when auditing interfaces.\n---\nbody\n",
                encoding="utf-8",
            )
            report = validate.Report()
            validate.check_frontmatter(root, report)
            self.assertTrue(any(i["code"] == "name-dir-mismatch" for i in report.errors))

    def test_catalog_is_valid(self):
        report = validate.Report()
        ids, sources = validate.check_catalog(SKILL, report)
        self.assertEqual(report.errors, [])
        self.assertGreater(len(ids), 100)
        self.assertTrue(sources)

    def test_duplicate_id_detected(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            catalog = root / "references" / "catalog"
            catalog.mkdir(parents=True)
            rule = {
                "id": "WD-T001", "name": "x", "category": "typography", "type": "style-signal",
                "detection": "x", "why": "x", "problematic_contexts": ["x"],
                "acceptable_contexts": ["x"], "actions": ["x"], "alternatives": ["x"],
                "severity": "low", "confidence": "high", "false_positives": ["x"],
                "platforms": ["web"], "accessibility": "x", "sources": ["S-WCAG22"],
            }
            (catalog / "a.json").write_text(json.dumps([rule]), encoding="utf-8")
            (catalog / "b.json").write_text(json.dumps([rule]), encoding="utf-8")
            report = validate.Report()
            validate.check_catalog(root, report)
            self.assertTrue(any(i["code"] == "duplicate-id" for i in report.errors))

    def test_undefined_source_detected(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "references").mkdir()
            (root / "references" / "sources.md").write_text("| S-KNOWN | source |\n", encoding="utf-8")
            report = validate.Report()
            validate.check_sources(root, ["S-MISSING"], report)
            self.assertTrue(any(i["code"] == "undefined-source" for i in report.errors))

    def test_broken_link_detected(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "a.md").write_text("[x](missing.md)", encoding="utf-8")
            report = validate.Report()
            validate.check_links(root, report)
            self.assertTrue(any(i["code"] == "broken-link" for i in report.errors))

    def test_real_repository_links_valid(self):
        report = validate.Report()
        validate.check_links(SKILL, report)
        self.assertEqual(report.errors, [])

    def test_main_valid_repository(self):
        code = validate.main([])
        self.assertEqual(code, 0)


if __name__ == "__main__":
    unittest.main()
