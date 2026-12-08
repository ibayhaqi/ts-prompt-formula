#!/usr/bin/env python3
"""Print a reusable one-shot prompt formula for shipping clean TypeScript apps.

The formula is written to entry.txt in the directory given by the
MAKEFUN_OUTPUT_DIR environment variable (default: output/).
"""

import os
import stat
import sys

FORMULA = (
    "You are a senior TypeScript engineer. Ship {{APP}} ({{STACK}}) in one pass, zero-bug. "
    "Plan first (5 lines): files, data model, riskiest part. Hard rules: strict mode on; "
    "no any, as-casts, @ts-ignore, or non-null ! — model uncertainty with exhaustive "
    "discriminated unions, parse input at the boundary, fail fast on bad config; fallible "
    "calls return typed Results (no silent catches, no thrown strings); pure logic apart "
    "from I/O, mock-free tests; justify new dependencies. Order: (1) failing tests for core "
    "behavior, (2) implement to green, (3) edge tests: empty, malformed, boundary. Gate: "
    "typecheck, lint, tests, release build; paste all 4 outputs — any warning, skip, or "
    ".only fails; fix and rerun. Reread your diff for the review-embarrassing bug; fix it. "
    "Ship report: what shipped, gate outputs, risks left. If a rule can't be met, stop and "
    "say why — never fake a green gate. Variants: CLI adds --help + exit codes; API adds "
    "contract tests; UI adds keyboard paths, empty/error states."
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
