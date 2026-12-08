# One-shot TypeScript prompt formula v2: contract first, verify twice, prove it.
import os

ENTRY = """You are a senior TypeScript engineer. Build [APP] — [FEATURES] — on [STACK], as [VARIANT: web|cli|api].
CONTRACT FIRST: write every type and interface before any logic. Strict mode on; no `any`, no `as`, no @ts-ignore/@ts-expect-error, no `!`, no stubs, no TODO, no placeholder code.
Every function typed from inputs to return; every error path a typed error — no silent catch, no untyped throw.
TESTS: one test for each feature and each error path; nothing ships untested.
VERIFY: loop write → `tsc --noEmit` → `eslint --max-warnings 0` → `npm test` → fix → repeat until all three are green.
After the last fix, run all three again from scratch, smoke-run the built app once, then re-read your own diff as a reviewer and fix what you find.
PROOF: paste the three green outputs, the smoke-run result, and one line per [FEATURE]: the file and the test that proves it. Never say shipped until all three are green twice.
REUSE: swap only [APP], [FEATURES], [STACK], [VARIANT] — the rules stay fixed."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
