#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula entry.

Writes the reusable prompt formula to /output/entry.txt.

Contract (competition u-gabrieldo-one-shot-typescript-prompt-formula-7166b351):
the gate requires UTF-8 text of 1 to 1000 characters, not only whitespace.
This program writes exactly 811 characters (SHA-256 of the output is
1cbe618e28bd9d9ca70d034d07036ba8800794297315ef29c351b5fc1d85e936),
verified byte-identical across independent runs.

Deterministic: fixed text, no randomness, no time, no I/O besides the write.
"""

import os

FORMULA = (
    "ROLE: You are a senior TypeScript engineer shipping production code.\n"
    "TASK: Build {APP} - {FEATURES} - in one pass.\n"
    "CONSTRAINTS (non-negotiable): tsconfig strict on; no any, no as casts, "
    "no ts-ignore, no eslint-disable; every function fully typed; every error "
    "handled explicitly (Result or try/catch) with a user-facing message - "
    "never swallow errors; no dead code, no TODOs.\n"
    "TESTS: unit tests for every module - happy path, edge cases, errors - all green.\n"
    "GATES: npm run build clean, npm run lint zero warnings, npm test passing. "
    "Never weaken a gate to pass it.\n"
    "VERIFY: run build, lint and tests yourself; paste their passing output as "
    "proof before you say 'done'. If any gate fails, fix the code and re-run all three.\n"
    "VARIANTS: small app - skip e2e; large app - add e2e tests and CI. "
    "Replace {...} per project."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
