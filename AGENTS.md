# Agent instructions

## Stack
- Python (>= 3.11) and R (>= 4.3), standard library / base R only.

## Conventions
- No hardcoded absolute paths. Use `Path(__file__)`-relative paths in Python and `here::here()` in R.
- Keep runnable scripts in `scripts/` and tests in `tests/`.
- Keep changes minimal and strictly scoped to the request.

## Before declaring a task done
1. Run every script you modified in `scripts/`.
2. List `tests/` and execute **all** test files inside it matching the project stack (do not skip tests even for small changes or comments).
3. In your final response, explicitly report every command you executed and its actual output or exit status.
4. Do not claim a test passes unless you actually ran it in this session.
