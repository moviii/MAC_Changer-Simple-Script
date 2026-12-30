"""Offline tests verifying mac_changer can be imported safely without side effects."""

import importlib
import io
from pathlib import Path
import sys
import unittest
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]


class ImportSafetyTests(unittest.TestCase):
    def setUp(self):
        if str(ROOT) not in sys.path:
            sys.path.insert(0, str(ROOT))

    def test_import_does_not_prompt_or_start_subprocess(self):
        saved_module = sys.modules.pop("mac_changer", None)
        self.addCleanup(
            lambda: sys.modules.__setitem__("mac_changer", saved_module)
            if saved_module is not None
            else sys.modules.pop("mac_changer", None)
        )

        stdout = io.StringIO()
        with patch(
            "builtins.input",
            side_effect=AssertionError("input() called on import"),
        ) as input_mock, patch(
            "subprocess.check_output",
            side_effect=AssertionError("check_output() called on import"),
        ) as check_mock, patch(
            "subprocess.run",
            side_effect=AssertionError("run() called on import"),
        ) as run_mock, patch(
            "subprocess.Popen",
            side_effect=AssertionError("Popen() called on import"),
        ) as popen_mock, patch("sys.stdout", stdout):
            module = importlib.import_module("mac_changer")

        self.assertEqual(stdout.getvalue(), "")
        input_mock.assert_not_called()
        check_mock.assert_not_called()
        run_mock.assert_not_called()
        popen_mock.assert_not_called()
        self.assertTrue(callable(module.main))
        self.assertTrue(callable(module.get_current_mac))
        self.assertTrue(callable(module.change_mac))
        self.assertTrue(callable(module.is_valid_mac))

    def test_main_happy_path_returns_exit_ok(self):
        import mac_changer

        stdout = io.StringIO()
        with patch("builtins.input", side_effect=["eth0", "00:11:22:33:44:66"]), \
                patch("subprocess.check_output", side_effect=[b"ether 00:11:22:33:44:55", b"ether 00:11:22:33:44:66"]), \
                patch("subprocess.run") as run_mock, \
                patch("sys.stdout", stdout):
            exit_code = mac_changer.main()

        self.assertEqual(exit_code, mac_changer.EXIT_OK)
        self.assertIn("MAC successfully changed to 00:11:22:33:44:66", stdout.getvalue())
        self.assertEqual(run_mock.call_count, 3)

    def test_main_invalid_mac_returns_validation_code_without_changing_mac(self):
        import mac_changer

        stdout = io.StringIO()
        with patch("builtins.input", side_effect=["eth0", "not-a-valid-mac"]), \
                patch("subprocess.check_output", return_value=b"ether 00:11:22:33:44:55"), \
                patch("subprocess.run") as run_mock, \
                patch("sys.stdout", stdout):
            exit_code = mac_changer.main()

        self.assertEqual(exit_code, mac_changer.EXIT_INVALID_INPUT)
        self.assertIn("Invalid MAC address format.", stdout.getvalue())
        run_mock.assert_not_called()


if __name__ == "__main__":
    unittest.main()
