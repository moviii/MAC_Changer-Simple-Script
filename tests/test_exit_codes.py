"""Offline mock-based tests for mac_changer.py exit codes."""

import io
from pathlib import Path
import runpy
import unittest
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = str(ROOT / "mac_changer.py")


class ExitCodeTests(unittest.TestCase):
    def _run(self, inputs, outputs):
        stdout = io.StringIO()
        with patch("builtins.input", side_effect=inputs), \
                patch("sys.stdout", stdout), \
                patch("subprocess.check_output", side_effect=outputs), \
                patch("subprocess.run") as run_mock:
            with self.assertRaises(SystemExit) as raised:
                runpy.run_path(SCRIPT, run_name="__main__")
        return raised.exception.code, stdout.getvalue(), run_mock

    def test_success_exits_zero(self):
        code, output, run_mock = self._run(
            ["eth0", "00:11:22:33:44:66"],
            [b"ether 00:11:22:33:44:55", b"ether 00:11:22:33:44:66"],
        )
        self.assertEqual(code, 0)
        self.assertIn("MAC successfully changed to 00:11:22:33:44:66", output)
        self.assertEqual(run_mock.call_count, 3)

    def test_verification_mismatch_exits_one(self):
        code, output, run_mock = self._run(
            ["eth0", "00:11:22:33:44:66"],
            [b"ether 00:11:22:33:44:55", b"ether 00:11:22:33:44:55"],
        )
        self.assertEqual(code, 1)
        self.assertIn("MAC address change failed.", output)
        self.assertEqual(run_mock.call_count, 3)

    def test_unreadable_updated_mac_exits_one(self):
        code, output, _ = self._run(
            ["eth0", "00:11:22:33:44:66"],
            [b"ether 00:11:22:33:44:55", b"no mac here"],
        )
        self.assertEqual(code, 1)
        self.assertIn("MAC address change failed.", output)

    def test_invalid_mac_exits_two_without_running_change(self):
        code, output, run_mock = self._run(
            ["eth0", "not-a-mac"],
            [b"ether 00:11:22:33:44:55"],
        )
        self.assertEqual(code, 2)
        self.assertIn("Invalid MAC address format.", output)
        run_mock.assert_not_called()

    def test_cancelled_input_exits_130(self):
        for exc in (KeyboardInterrupt, EOFError):
            with self.subTest(exc=exc.__name__):
                code, output, run_mock = self._run([exc()], [])
                self.assertEqual(code, 130)
                self.assertIn("Operation cancelled.", output)
                run_mock.assert_not_called()


if __name__ == "__main__":
    unittest.main()
