"""Tests for the one-shot TypeScript prompt formula entry."""

import hashlib
import importlib.util
import os
import stat
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
MAIN_PATH = REPO_ROOT / "main.py"
EXPECTED_SHA256 = "f0beb44069f67b47f3aeb775516169e54004ee6667a1d9fc87f174e587204876"


def load_main_module():
    spec = importlib.util.spec_from_file_location("entry_main", MAIN_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class FormulaShapeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.module = load_main_module()

    def test_formula_length_bounds(self):
        self.assertGreaterEqual(len(self.module.FORMULA), 1)
        self.assertLessEqual(len(self.module.FORMULA), 1000)
        self.assertEqual(len(self.module.FORMULA), 988)

    def test_formula_not_whitespace_only(self):
        self.assertTrue(self.module.FORMULA.strip())

    def test_placeholders_present(self):
        self.assertIn("{{APP}}", self.module.FORMULA)
        self.assertIn("{{STACK}}", self.module.FORMULA)

    def test_key_beats_present(self):
        beats = [
            "strict mode",
            "typed Results",
            "paste all 4 outputs",
            "never fake a green gate",
            "Variants:",
        ]
        for beat in beats:
            with self.subTest(beat=beat):
                self.assertIn(beat, self.module.FORMULA)


class ValidateTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.module = load_main_module()

    def test_validate_accepts_formula(self):
        self.assertEqual(
            self.module.validate(self.module.FORMULA), self.module.FORMULA
        )

    def test_validate_rejects_whitespace_only(self):
        with self.assertRaises(ValueError):
            self.module.validate("   \n\t  ")

    def test_validate_rejects_empty(self):
        with self.assertRaises(ValueError):
            self.module.validate("")

    def test_validate_rejects_1001_chars(self):
        with self.assertRaises(ValueError):
            self.module.validate("x" * 1001)

    def test_validate_accepts_bounds(self):
        self.assertEqual(self.module.validate("x"), "x")
        self.assertEqual(self.module.validate("x" * 1000), "x" * 1000)


class DeterministicOutputTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.module = load_main_module()

    def run_entry(self, output_dir):
        env = dict(os.environ)
        env["MAKEFUN_OUTPUT_DIR"] = str(output_dir)
        result = subprocess.run(
            [sys.executable, str(MAIN_PATH)],
            cwd=str(REPO_ROOT),
            env=env,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, msg=result.stderr)
        self.assertEqual(result.stdout.strip(), self.module.FORMULA)
        return Path(output_dir) / "entry.txt"

    def test_two_runs_byte_identical(self):
        with tempfile.TemporaryDirectory() as first, tempfile.TemporaryDirectory() as second:
            first_entry = self.run_entry(Path(first) / "out")
            second_entry = self.run_entry(Path(second) / "out")

            first_bytes = first_entry.read_bytes()
            second_bytes = second_entry.read_bytes()

            self.assertEqual(first_bytes, second_bytes)
            self.assertEqual(
                first_bytes.decode("utf-8"), self.module.FORMULA + "\n"
            )
            # 988 chars + newline; em-dashes make it 995 UTF-8 bytes.
            self.assertEqual(len(first_bytes), 995)
            self.assertEqual(len(first_bytes.decode("utf-8")), 989)
            self.assertEqual(
                hashlib.sha256(first_bytes).hexdigest(), EXPECTED_SHA256
            )
            for entry in (first_entry, second_entry):
                mode = stat.S_IMODE(os.stat(entry).st_mode)
                self.assertEqual(mode, 0o644)


if __name__ == "__main__":
    unittest.main()
