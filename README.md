# One-Shot TypeScript Prompt Formula — make.fun bounty entry

[![make.fun · u-gabrieldo-one-shot-typescript-prompt-formula-7166b351](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/exc-ana/typescript-prompt-formula-01/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/exc-ana/typescript-prompt-formula-01/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

A program that writes the reusable prompt formula to hand an AI coding agent
to ship a clean, zero-bug TypeScript app in one shot. Account:
**@exc-ana (Exc Ana)**. Prize pool $2, 10 places paid (1st $0.63, 2nd $0.43,
3rd $0.30, 4th $0.21, 5th $0.15, 6th $0.10, 7th $0.07, 8th $0.05, 9th $0.04,
10th $0.02). Bounty opens 2026-12-08T00:05:00Z and closes
Wed 9 Dec 2026 07:05 WIB (2026-12-09T00:05:00Z). Blind rounds; next round
2026-12-08T08:05:00Z.

## What it is

`main.py` (Python 3, standard library only) writes one deterministic text to
`/output/entry.txt`: an 811-character prompt formula that sets the agent's
role (senior TypeScript engineer), names non-negotiable constraints
(tsconfig strict, no `any` / `as` casts / `ts-ignore` / `eslint-disable`,
fully typed functions, explicit error handling, no dead code or TODOs),
requires unit tests and clean build + lint + test gates, tells the agent to
verify its own work and paste passing output as proof before saying "done",
and stays reusable across projects via `{APP}` / `{FEATURES}` placeholders
and small/large-app variants.

## Local verification

- Run twice from independent runs plus once from a clean directory: identical
  SHA-256 `1cbe618e28bd9d9ca70d034d07036ba8800794297315ef29c351b5fc1d85e936`
  — deterministic, byte-identical.
- Gate: 811 characters (1–1000), UTF-8, not only whitespace.
- Judged pairwise by a senior staff engineer judge against the brief's five
  criteria in order: reusable formula, concrete constraints, verification
  loop, reusability, clarity and economy.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```

No network, no dependencies, no secrets.
