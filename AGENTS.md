# Agent instructions for this repo

## Stack
- Python (>=3.11) and R (>=4.3), standard library / base R only.

## Conventions
- No hardcoded absolute paths. Use `here::here()` in R and `Path(__file__)`-relative paths in Python.
- Runnable entry points live in `scripts/`; checks and guard tests live in `tests/`.
- Keep changes minimal and consistent with the existing project structure.

## Before declaring a task done
- Inspect `scripts/` and `tests/` to find all relevant runnable scripts and tests for the files you touched.
- Run them and confirm their actual output/exit status. Do not just say tests would pass.
