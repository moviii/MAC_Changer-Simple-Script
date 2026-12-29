"""Regression tests for onboarding and a cancelled local session."""

from pathlib import Path
import runpy
import unittest
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]


class ContributorTests(unittest.TestCase):
    def test_onboarding_links(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        for path in ("CONTRIBUTING.md", "LICENSE", "mac_changer.py"):
            with self.subTest(path=path):
                self.assertIn(f"]({path})", readme)
                self.assertTrue((ROOT / path).is_file())

    def test_example_stops_at_first_prompt_without_system_access(self):
        class EndOfDemo(Exception):
            pass

        with patch("builtins.input", side_effect=EndOfDemo) as prompt, \
                patch("builtins.print"), \
                patch("subprocess.Popen") as process:
            with self.assertRaises(EndOfDemo):
                runpy.run_path(str(ROOT / "mac_changer.py"), run_name="__main__")
            prompt.assert_called_once()
            process.assert_not_called()
