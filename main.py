# One-Shot TypeScript Prompt Formula
# make.fun competition: u-gabrieldo-one-shot-typescript-prompt-formula-7166b351
# Writes the formula to /output/entry.txt (1-1000 chars, UTF-8).
# Judge (senior staff engineer, pairwise) asks which formula they would hand
# their own team before a sprint. Brief rewards, in order: a role, concrete
# engineering constraints (strict typing with no escape hatches, explicit error
# handling, tests, clean build + lint gate), self-verification + proof before
# "shipped", and adaptability across projects via placeholders.
#
# Winner-bar (from the same format's prior winner, Shorts Formula q=79.2):
# a dense, concrete spec — named tools, numbered gates, real thresholds, no
# filler. This formula's angle vs the field's flat "strict types + proof"
# checklist: numbered gates G1-G4 with a stop rule, a self-review step, and a
# proof pack — a loop the agent runs, not a list it reads.

import os

FORMULA = (
    "Role: senior TypeScript engineer; ship [APP]'s [FEATURE] in one pass, "
    "zero bugs. Rules: strict TS - no any, no unknown casts, no @ts-ignore, "
    "no eslint-disable; every function explicitly typed; every error a named "
    "Error subclass or typed Result, never a silent catch; one typed store, "
    "no module-level mutable singletons. Build types first, then logic, then "
    "tests. Gates before 'shipped': G1 tsc --noEmit zero errors; G2 eslint "
    "--max-warnings 0; G3 vitest, >=90% coverage on new code, one test per "
    "error branch; G4 npm run build green. Self-review: name three ways the "
    "code could still be wrong and the test ruling each out. Proof pack: "
    "paste G1-G4 outputs verbatim. If any gate fails twice, stop, report the "
    "failing gate and the smallest failing case - never weaken a check to "
    "pass it. Short variant: keep the role and G1-G4, drop the self-review "
    "sentence. Placeholders [APP] [FEATURE] [STORE] [TEST_CMD]: fill all, "
    "leave none."
)

# The gate: /output/entry.txt must be UTF-8 text of 1 to 1000 characters, not
# only white space — exactly ONE text. Fail loudly instead of writing an
# invalid entry.
chars = len(FORMULA)
if chars < 1 or chars > 1000 or not FORMULA.strip():
    raise SystemExit(f"formula is {chars} chars; must be 1-1000 non-blank chars")
if "\n" in FORMULA or "\r" in FORMULA:
    raise SystemExit("formula must be a single text (no newline characters)")
# Rubric self-check: the formula must name the role, the no-escape-hatch rule,
# the four gates, the proof pack, and the placeholders — a formula missing any
# of these fails its own brief.
for required in ("senior TypeScript engineer", "no any", "G1 tsc",
                 "G4 npm run build", "Proof pack", "[APP]"):
    if required not in FORMULA:
        raise SystemExit(f"formula is missing required element: {required}")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(FORMULA)
print(FORMULA)
