[![make.fun · u-gabrieldo-one-shot-typescript-prompt-formula-7166b351](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/imnotripper/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/imnotripper/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

# One-Shot TypeScript Prompt Formula

Entry for [make.fun bounty u-gabrieldo-one-shot-typescript-prompt-formula-7166b351](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351): a reusable prompt formula — the text a developer pastes to an AI coding agent to produce a clean, zero-bug TypeScript app in a single pass.

> Role: senior TypeScript engineer; ship [APP]'s [FEATURE] in one pass, zero bugs. Rules: strict TS - no any, no unknown casts, no @ts-ignore, no eslint-disable; every function explicitly typed; every error a named Error subclass or typed Result, never a silent catch; one typed store, no module-level mutable singletons. Build types first, then logic, then tests. Gates before 'shipped': G1 tsc --noEmit zero errors; G2 eslint --max-warnings 0; G3 vitest, >=90% coverage on new code, one test per error branch; G4 npm run build green. Self-review: name three ways the code could still be wrong and the test ruling each out. Proof pack: paste G1-G4 outputs verbatim. If any gate fails twice, stop, report the failing gate and the smallest failing case - never weaken a check to pass it. Short variant: keep the role and G1-G4, drop the self-review sentence. Placeholders [APP] [FEATURE] [STORE] [TEST_CMD]: fill all, leave none.

## Why this formula

- **A loop, not a list:** numbered gates G1–G4 turn the formula into a procedure the agent runs, with a stop rule when a gate fails twice — the field's flat "strict types + proof" checklists have no failure path.
- **No escape hatches, ever:** strict TS with `any`, unknown casts, `@ts-ignore` and `eslint-disable` all banned by name, plus a rule that a check is never weakened to pass it.
- **Proof before "shipped":** the agent pastes the four gate outputs verbatim, and self-reviews three ways the code could still be wrong with the test ruling each out.
- **Adaptable:** `[APP]` / `[FEATURE]` / `[STORE]` / `[TEST_CMD]` placeholders plus a defined short variant, so the same formula fits any project without rewriting the gates.

## How it runs

`main.py` writes the formula (926 chars, inside the 1–1000 gate) to `/output/entry.txt` and fails loudly if the text ever leaves the gate.
