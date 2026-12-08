# One-Shot TypeScript Prompt Formula

A tiny, deterministic program that emits a reusable prompt formula for
getting a clean, bug-free TypeScript app out of an AI coding agent in a
single pass.

## What the program does

`main.py` holds the formula in the `FORMULA` constant, assembled from
named segments (`OPENING`, `HARD_RULES`, `ORDER`, `GATE`, `CLOSE`,
`VARIANTS`) so each beat can be reviewed on its own. On every run it:

1. validates the formula (1–1000 characters, not whitespace-only),
2. prints the formula to stdout,
3. writes the formula plus a trailing newline to `entry.txt` inside the
   output directory, creating the directory if needed and setting the
   file mode to `0644`.

The output is deterministic: repeated runs produce a byte-identical
`entry.txt` (SHA-256
`f0beb44069f67b47f3aeb775516169e54004ee6667a1d9fc87f174e587204876`).

## How to run it

```sh
python3 main.py
```

By default the entry is written to `output/entry.txt`. Point
`MAKEFUN_OUTPUT_DIR` at another directory to write it elsewhere:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/my-output python3 main.py
```

## How to run the tests

```sh
python3 -m unittest discover -s tests
```

The tests cover the length bounds, the `{{APP}}` / `{{STACK}}`
placeholders, the key beats of the formula, the `validate` accept/reject
cases, and deterministic output across two runs (byte-identical files,
mode `0644`, expected SHA-256).

## The formula in short

The formula tells a senior-engineer persona to ship `{{APP}}` on
`{{STACK}}` in one pass. Its beats:

- **Plan first** — five lines covering files, data model, and the
  riskiest part, before any code.
- **Hard rules** — strict mode with no escape hatches (`any`, casts,
  `@ts-ignore`, non-null `!`); exhaustive discriminated unions; input
  parsed at the boundary; fail-fast on bad config; typed `Result`
  returns instead of silent catches or thrown strings; pure logic kept
  apart from I/O with mock-free tests; new dependencies justified.
- **Order** — failing tests for core behavior first, then implement to
  green, then edge-case tests (empty, malformed, boundary).
- **Ship gate** — typecheck, lint, tests, and release build must all
  pass with their outputs pasted as proof; any warning, skip, or
  `.only` fails the gate.
- **Self-review** — reread the diff hunting the bug that would
  embarrass you in review, then fix it.
- **Ship report** — what shipped, the gate outputs, and the risks left;
  if a rule cannot be met, stop and say why rather than faking a green
  gate.
- **Variants** — small add-ons for CLI (`--help` + exit codes), API
  (contract tests), and UI (keyboard paths, empty/error states).

The design notes, including how each beat maps to the judging criteria,
live in `docs/konsep.md`.

## License

MIT — see `LICENSE`.
