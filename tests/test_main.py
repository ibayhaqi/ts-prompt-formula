"""Tests for main.py: formula validity and deterministic 0644 output."""

import os
import stat
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import main


class FormulaTest(unittest.TestCase):
    def test_length_within_bounds(self):
        self.assertGreaterEqual(len(main.FORMULA), 1)
        self.assertLessEqual(len(main.FORMULA), 1000)

    def test_not_only_whitespace(self):
        self.assertTrue(main.FORMULA.strip())

    def test_placeholders_present(self):
        self.assertIn("{{APP}}", main.FORMULA)
        self.assertIn("{{STACK}}", main.FORMULA)

    def test_validate_accepts_formula(self):
        main.validate(main.FORMULA)  # must not raise

    def test_validate_rejects_bad_text(self):
        with self.assertRaises(ValueError):
            main.validate("   ")
        with self.assertRaises(ValueError):
            main.validate("x" * 1001)


class OutputTest(unittest.TestCase):
    def run_main(self, out_dir):
        env = dict(os.environ, MAKEFUN_OUTPUT_DIR=out_dir)
        result = subprocess.run(
            [sys.executable, os.path.join(os.path.dirname(__file__), "..", "main.py")],
            capture_output=True,
            text=True,
            env=env,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        return result

    def test_deterministic_0644_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            dir_a = os.path.join(tmp, "a")
            dir_b = os.path.join(tmp, "b")
            self.run_main(dir_a)
            self.run_main(dir_b)
            with open(os.path.join(dir_a, "entry.txt"), "rb") as fh:
                bytes_a = fh.read()
            with open(os.path.join(dir_b, "entry.txt"), "rb") as fh:
                bytes_b = fh.read()
            self.assertEqual(bytes_a, bytes_b)
            self.assertEqual(bytes_a.decode("utf-8"), main.FORMULA + "\n")
            mode = stat.S_IMODE(os.stat(os.path.join(dir_a, "entry.txt")).st_mode)
            self.assertEqual(mode, 0o644)


if __name__ == "__main__":
    unittest.main()
