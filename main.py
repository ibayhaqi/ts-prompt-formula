"""One-shot TypeScript prompt formula entry.

Prints the formula and writes it to entry.txt inside the output
directory named by MAKEFUN_OUTPUT_DIR (default: "output").
"""

import os
import stat
import sys


# The formula is kept in named segments so each beat can be reviewed
# and maintained on its own; joining with single spaces reproduces
# the submitted text byte for byte.
OPENING = (
    "You are a senior TypeScript engineer. "
    "Ship {{APP}} ({{STACK}}) in one pass, zero-bug. "
    "Plan first (5 lines): files, data model, riskiest part."
)
HARD_RULES = (
    "Hard rules: strict mode on; no any, as-casts, @ts-ignore, or "
    "non-null ! \u2014 model uncertainty with exhaustive discriminated "
    "unions, parse input at the boundary, fail fast on bad config; "
    "fallible calls return typed Results (no silent catches, no thrown "
    "strings); pure logic apart from I/O, mock-free tests; justify new "
    "dependencies."
)
ORDER = (
    "Order: (1) failing tests for core behavior, (2) implement to green, "
    "(3) edge tests: empty, malformed, boundary."
)
GATE = (
    "Gate: typecheck, lint, tests, release build; paste all 4 outputs "
    "\u2014 any warning, skip, or .only fails; fix and rerun."
)
CLOSE = (
    "Reread your diff for the review-embarrassing bug; fix it. "
    "Ship report: what shipped, gate outputs, risks left. "
    "If a rule can't be met, stop and say why \u2014 never fake a green "
    "gate."
)
VARIANTS = (
    "Variants: CLI adds --help + exit codes; API adds contract tests; "
    "UI adds keyboard paths, empty/error states."
)

FORMULA = " ".join([OPENING, HARD_RULES, ORDER, GATE, CLOSE, VARIANTS])


def validate(text):
    """Raise ValueError unless text is 1..1000 chars and not blank."""
    if not isinstance(text, str):
        raise ValueError("formula must be a string")
    if not 1 <= len(text) <= 1000:
        raise ValueError("formula must be 1..1000 characters long")
    if not text.strip():
        raise ValueError("formula must not be only whitespace")
    return text


def main():
    validate(FORMULA)
    print(FORMULA)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(FORMULA + "\n")
    os.chmod(entry_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return 0


if __name__ == "__main__":
    sys.exit(main())
