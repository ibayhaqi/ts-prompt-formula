#!/usr/bin/env python3
"""Print a reusable one-shot prompt formula for shipping clean TypeScript apps.

The formula is written to entry.txt in the directory given by the
MAKEFUN_OUTPUT_DIR environment variable (default: output/).
"""

import os
import stat
import sys

FORMULA = (
    "You are a senior TypeScript engineer. Ship {{APP}} ({{STACK}}) in one pass, zero bugs. "
    "Hard rules: strict mode on; no any, no as-casts, no @ts-ignore — model uncertainty with "
    "discriminated unions and parse all external input at the boundary; every fallible call "
    "returns a typed Result (no silent catches, no thrown strings); keep pure logic apart from "
    "I/O so it tests without mocks. Build order: (1) failing tests for the core behavior, "
    "(2) implement until green, (3) edge-case tests for empty, malformed, and boundary inputs. "
    "Ship gate: run typecheck, lint, tests, and the production build, then paste the real output "
    "of all four — any warning or error fails the gate; fix and rerun. Then reread your diff "
    "once, hunting the bug that would embarrass you in review, and fix what you find. End with a "
    "ship report: what shipped, the four gate outputs, and every risk you could not remove. If "
    "any rule cannot be met, stop and say exactly why — never fake a green gate."
)


def validate(text):
    if not (1 <= len(text) <= 1000):
        raise ValueError("formula must be 1-1000 characters")
    if not text.strip():
        raise ValueError("formula must not be only whitespace")


def main():
    validate(FORMULA)
    print(FORMULA)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(FORMULA + "\n")
    os.chmod(out_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return 0


if __name__ == "__main__":
    sys.exit(main())
