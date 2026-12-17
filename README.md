# S2 - Programming Constructs

Repository for Session 2 exercises in Python and R, organized into a standard project layout.

## How to run it

    python3 scripts/script_test_loop.py
    Rscript scripts/script_test_loop.r
    python3 tests/ex2_value0.py
    Rscript tests/ex2_value0.r

## What should I see?
- scripts/script_test_loop.py and .r print the numbers from 2 to 5 (this is number 2 ... this is number 5).
- tests/ex2_value0.py prints Normale: 2.6666666666666665, Con None: 2.0, and then intentionally halts with AssertionError: no positive values in input on the negative-only case.
- tests/ex2_value0.r prints [1] 2.666667, [1] 2, and then intentionally halts with Error in mean_positive(c(-1, -2, -3)) : length(positives) > 0 is not TRUE.

## What are the parts?
- scripts/ — runnable loop exercises (script_test_loop.py, script_test_loop.r)
- tests/ — input-validation guard checks (ex2_value0.py, ex2_value0.r)
- src/ — reserved for reusable source functions
- data/, output/, prompts/ — reserved for data, generated outputs, and archived prompts

## What does this depend on?
- Python 3 (standard library only)
- R / Rscript (base R only)
- `gemini-flash-latest` (checked 2026-12-17)
- `Gemini 3.6 Flash` (checked 2026-12-17 — validated Exercise 3 `AGENTS.md` compliance)
