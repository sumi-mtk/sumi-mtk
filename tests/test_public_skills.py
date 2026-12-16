import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class PublicSkillScriptsTest(unittest.TestCase):
    def test_yomiyasu_lint_runs(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "skills/yomiyasu/scripts/yomiyasu_lint.py"), "--json"],
            input="今日は晴れです。\n",
            capture_output=True,
            text=True,
            check=True,
        )
        report = json.loads(result.stdout)
        self.assertTrue(report["is_clean"])

    def test_yomiyasu_diff_runs(self):
        with tempfile.TemporaryDirectory() as tmp:
            before = Path(tmp) / "before.txt"
            after = Path(tmp) / "after.txt"
            before.write_text("今日は晴れです。\n", encoding="utf-8")
            after.write_text("今日はよく晴れています。\n", encoding="utf-8")
            result = subprocess.run(
                [
                    sys.executable,
                    str(ROOT / "skills/yomiyasu/scripts/yomiyasu_diff.py"),
                    str(before),
                    str(after),
                    "--json",
                ],
                capture_output=True,
                text=True,
                check=True,
            )
            report = json.loads(result.stdout)
            self.assertIn("markers", report)

    def test_cloud_diagram_icon_lookup_runs(self):
        result = subprocess.run(
            [
                sys.executable,
                str(ROOT / "skills/cloud-diagram/scripts/icon_lookup.py"),
                "lambda",
                "aws",
            ],
            capture_output=True,
            text=True,
            check=True,
        )
        icon = json.loads(result.stdout)
        self.assertEqual(icon["resIcon"], "mxgraph.aws4.lambda_function")

    def test_cloud_diagram_validator_runs(self):
        with tempfile.TemporaryDirectory() as tmp:
            diagram = Path(tmp) / "sample.drawio"
            diagram.write_text(
                '<mxfile><diagram><mxGraphModel defaultFontFamily="Noto Sans JP">'
                '<root><mxCell id="0"/><mxCell id="1" parent="0"/></root>'
                '</mxGraphModel></diagram></mxfile>\n',
                encoding="utf-8",
            )
            result = subprocess.run(
                [
                    sys.executable,
                    str(ROOT / "skills/cloud-diagram/scripts/validate_drawio.py"),
                    str(diagram),
                ],
                capture_output=True,
                text=True,
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
