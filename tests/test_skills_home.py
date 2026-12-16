import contextlib
import io
import json
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import build_catalog  # noqa: E402
import new_skill  # noqa: E402
import skilllib  # noqa: E402
import validate  # noqa: E402


def build(root: Path, *extra: str) -> int:
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        return build_catalog.main(["--root", str(root), *extra])


def write_fixture(root: Path) -> None:
    (root / "skills" / "demo" / "references").mkdir(parents=True)
    (root / "templates").mkdir()
    (root / "docs").mkdir()
    (root / "README.md").write_text(
        "# Demo\n\n<!-- skills:start -->\n<!-- skills:end -->\n",
        encoding="utf-8",
    )
    (root / "templates" / "SKILL.md.tmpl").write_text(
        "---\nname: __NAME__\ndescription: __DESCRIPTION__\nlicense: __LICENSE__\n---\n\n# __NAME__\n\n手順。\n",
        encoding="utf-8",
    )
    (root / "skills" / "demo" / "SKILL.md").write_text(
        "---\n"
        "name: demo\n"
        "description: Demo skill for tests. Use when testing.\n"
        "license: MIT\n"
        "---\n\n"
        "# Demo\n\n"
        "`references/guide.md` を読む。\n",
        encoding="utf-8",
    )
    (root / "skills" / "demo" / "references" / "guide.md").write_text("# Guide\n", encoding="utf-8")
    catalog = {
        "schema_version": 1,
        "review_interval_days": 90,
        "skills": [
            {
                "name": "demo",
                "path": "skills/demo",
                "category": "writing",
                "tags": ["demo"],
                "summary": "テスト用のデモスキル",
                "status": "stable",
                "last_reviewed": "2026-12-16",
                "review_by": "2027-03-16",
                "provenance": "original",
                "license": "MIT",
            }
        ],
    }
    (root / "catalog.json").write_text(
        json.dumps(catalog, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    build(root)


class FrontmatterTest(unittest.TestCase):
    def test_plain_and_block_scalars(self):
        text = (
            "---\n"
            "name: demo\n"
            "description: |\n"
            "  first line\n"
            "  second line\n"
            "license: MIT\n"
            "metadata:\n"
            "  category: \"writing\"\n"
            "---\n\n"
            "# Body\n"
        )
        meta, body = skilllib.parse_frontmatter(text)
        self.assertEqual(meta["name"], "demo")
        self.assertEqual(meta["description"], "first line\nsecond line")
        self.assertEqual(meta["metadata"], {"category": "writing"})
        self.assertEqual(body, "# Body")

    def test_folded_scalar(self):
        meta, _ = skilllib.parse_frontmatter("---\ndescription: >\n  a\n  b\n---\nbody\n")
        self.assertEqual(meta["description"], "a b")

    def test_missing_closing_marker(self):
        with self.assertRaises(ValueError):
            skilllib.parse_frontmatter("---\nname: demo\n")


class ValidationTest(unittest.TestCase):
    def test_fixture_is_valid(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_fixture(root)
            result = validate.validate_repo(root, today=date(2026, 12, 16), strict_review=True)
            self.assertEqual(result["errors"], [])
            self.assertEqual(result["skill_count"], 1)

    def test_broken_link_is_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_fixture(root)
            (root / "docs" / "guide.md").write_text("[missing](nope.md)\n", encoding="utf-8")
            result = validate.validate_repo(root, today=date(2026, 12, 16))
            self.assertTrue(any("リンク先が無い" in error for error in result["errors"]))

    def test_privacy_guard_reports_without_echoing_line(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_fixture(root)
            (root / "docs" / "private.md").write_text("path=/Users/example/.agent/skills\n", encoding="utf-8")
            result = validate.validate_repo(root, today=date(2026, 12, 16))
            self.assertTrue(any("local home path" in error for error in result["errors"]))
            self.assertFalse(any("example" in error for error in result["errors"]))

    def test_review_due_is_warning_or_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_fixture(root)
            result = validate.validate_repo(root, today=date(2027, 3, 17))
            self.assertEqual(result["errors"], [])
            self.assertTrue(any("レビュー期限切れ" in warning for warning in result["warnings"]))
            strict = validate.validate_repo(root, today=date(2027, 3, 17), strict_review=True)
            self.assertTrue(any("レビュー期限切れ" in error for error in strict["errors"]))

    def test_name_mismatch_is_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_fixture(root)
            skill = root / "skills" / "demo" / "SKILL.md"
            skill.write_text(skill.read_text(encoding="utf-8").replace("name: demo", "name: other"), encoding="utf-8")
            result = validate.validate_repo(root, today=date(2026, 12, 16))
            self.assertTrue(any("一致しない" in error for error in result["errors"]))

    def test_stray_skill_file_is_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_fixture(root)
            stray = root / "templates" / "SKILL.md"
            stray.write_text("---\nname: stray\ndescription: stray\nlicense: MIT\n---\nbody\n", encoding="utf-8")
            result = validate.validate_repo(root, today=date(2026, 12, 16))
            self.assertTrue(any("SKILL.md は skills/<name>/SKILL.md にだけ置く" in error for error in result["errors"]))

    def test_unpinned_workflow_action_is_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_fixture(root)
            workflows = root / ".github" / "workflows"
            workflows.mkdir(parents=True)
            workflow = workflows / "ci.yml"
            workflow.write_text(
                "on: push\njobs:\n  test:\n    steps:\n      - uses: actions/checkout@v4\n",
                encoding="utf-8",
            )
            result = validate.validate_repo(root, today=date(2026, 12, 16))
            self.assertTrue(any("commit SHA" in error for error in result["errors"]))
            workflow.write_text(
                "on: push\njobs:\n  test:\n    steps:\n"
                "      - uses: actions/checkout@" + "a" * 40 + "\n",
                encoding="utf-8",
            )
            result = validate.validate_repo(root, today=date(2026, 12, 16))
            self.assertEqual(result["errors"], [])

    def test_review_window_must_match_interval(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_fixture(root)
            catalog = skilllib.load_catalog(root)
            catalog["skills"][0]["review_by"] = "2027-03-15"
            skilllib.dump_catalog(root, catalog)
            build(root)
            result = validate.validate_repo(root, today=date(2026, 12, 16))
            self.assertTrue(any("last_reviewed + 90日" in error for error in result["errors"]))


class CatalogTest(unittest.TestCase):
    def test_generated_docs_detect_drift_and_update(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_fixture(root)
            self.assertEqual(build(root, "--check"), 0)
            catalog = skilllib.load_catalog(root)
            catalog["skills"][0]["summary"] = "更新後の概要"
            skilllib.dump_catalog(root, catalog)
            self.assertEqual(build(root, "--check"), 1)
            self.assertEqual(build(root), 0)
            self.assertEqual(build(root, "--check"), 0)
            self.assertIn("更新後の概要", (root / "skills" / "README.md").read_text(encoding="utf-8"))

    def test_new_skill_scaffold(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_fixture(root)
            skill_dir = new_skill.create_skill(
                root,
                "second-skill",
                "ui",
                "二つ目のスキル",
                ["ui"],
                today=date(2026, 12, 16),
            )
            self.assertTrue((skill_dir / "SKILL.md").is_file())
            build(root)
            result = validate.validate_repo(root, today=date(2026, 12, 16), strict_review=True)
            self.assertEqual(result["errors"], [])
            self.assertEqual(result["skill_count"], 2)


class RepositoryTest(unittest.TestCase):
    def test_this_repository_is_valid(self):
        result = validate.validate_repo(ROOT, today=date(2026, 12, 16), strict_review=True)
        self.assertEqual(result["errors"], [])
        self.assertGreaterEqual(result["skill_count"], 4)


if __name__ == "__main__":
    unittest.main()
