"""One-shot TypeScript prompt formula: writes the reusable prompt to /output/entry.txt."""
import os

ENTRY = """You are a senior TypeScript engineer. Build [APP]: [FEATURES], using [STACK]. VARIANT: [web|cli|api].
NON-NEGOTIABLE: 1) strict mode on; no `any`, no `as` casts, no @ts-ignore/@ts-expect-error, no `!`. 2) Every function fully typed, inputs to return; no untyped boundaries. 3) Every error path handled with a typed error \u2014 no silent catch, no untyped throw, no TODO. 4) Tests for every feature and every error path; no feature ships untested.
VERIFY BEFORE DONE: loop write \u2192 `tsc --noEmit` \u2192 `eslint --max-warnings 0` \u2192 `npm test` \u2192 fix \u2192 repeat until all three are green. No step skipped, no failure deferred.
PROOF: paste the three outputs, plus one line per [FEATURE]: file + test that proves it. Never say shipped until all three are green.
REUSE: change only [APP], [FEATURES], [STACK], [VARIANT] \u2014 the rules never change."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
