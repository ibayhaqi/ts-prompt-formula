#!/usr/bin/env python3
"""Print a reusable one-shot prompt formula for shipping clean TypeScript apps.

The formula is written to entry.txt in the directory given by the
MAKEFUN_OUTPUT_DIR environment variable (default: output/).
"""

import os
import stat
import sys

FORMULA = (
    "You are a senior TypeScript engineer shipping {{APP}} ({{STACK}}) in one pass. "
    "Non-negotiables: strict mode on; zero any, as-casts, or @ts-ignore — model uncertainty "
    "with discriminated unions and parse external input at the boundary; every fallible call "
    "returns a typed Result, no silent catches, no thrown strings; pure logic separated from "
    "I/O so it is testable without mocks. Build in this order: (1) write the failing tests for "
    "the core behavior first, (2) implement until green, (3) add edge-case tests for empty, "
    "malformed, and boundary inputs. Ship gate — run and paste the actual output of: typecheck, "
    "lint, tests, production build. All four must be clean; a warning is a failure. Then re-read "
    "your diff once hunting for the bug you would be embarrassed by in review, and fix what you "
    "find. Finish with a ship report: what was built, the four gate outputs, and any risk you "
    "could not eliminate. If a constraint cannot be met, stop and say exactly why — never fake "
    "a green gate."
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
