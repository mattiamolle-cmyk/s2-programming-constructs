# Agent instructions for this repo

## Stack
Python (>=3.11) and R (>=4.3), standard library / base R only.

## Conventions
- No hardcoded absolute paths. Use `here::here()` in R and `Path(__file__)`-relative paths in Python.
- Runnable entry points live in `scripts/`; checks and guard tests live in `tests/`.

## Model used
- `openrouter/nvidia/nemotron-3.5-lightning:free` (checked 2026-12-17)

## Before declaring a task done
Run the scripts and tests and confirm their output:
- `python3 scripts/script_test_loop.py`
- `Rscript scripts/script_test_loop.r`
- `python3 tests/ex2_value0.py` (negative-only case must raise `AssertionError`)
- `Rscript tests/ex2_value0.r` (negative-only case must halt via `stopifnot`)
