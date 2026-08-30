# Lesson 14 — Ruff, Clean Code & Type-Hint Quality

## Status
**Completed**

## Goal
Improve Project Atlas code quality using automated linting/formatting, clean-code principles, and practical Python type hints without overengineering.

## Ruff: Linting and Formatting

Ruff now handles much of the repetitive mechanical quality work.

```bash
ruff check .
ruff check . --fix
ruff format . --check
ruff format app tests
```

- `ruff check` detects enabled lint violations.
- `--fix` applies eligible automatic fixes.
- `ruff format --check` previews formatting changes.
- `ruff format` rewrites formatting consistently.

Issues encountered included:
- `F401` — unused imports
- `I001` — import ordering/formatting
- `SIM103` — unnecessary Boolean `if/else`

Example:

```python
if user_input == "yes":
    return True
else:
    return False
```

was simplified to:

```python
return user_input == "yes"
```

We did not blindly enable `--unsafe-fixes`; changes requiring judgment were reviewed manually.

## Linter vs Formatter vs Tests

```text
Ruff linter    → detects static code-quality problems
Ruff formatter → standardizes layout
pytest         → verifies application behavior
```

Professional workflow:

```text
Code → Format → Lint → Tests → Git/PR
```

Formatting is intended to preserve behavior, but tests are still run afterward.

## Clean Code — Naming

Names should describe what a value **is**, rather than the action used to create it.

```python
convert_stock_dict = stock_to_dict(stock)
```

became:

```python
stock_dict = stock_to_dict(stock)
```

and:

```python
savedstock = dict_to_stock(item)
```

became:

```python
saved_stock = dict_to_stock(item)
```

Because `collect_stock_input()` returns a complete `Stock` object, `stock` is clearer than `stock_input`.

General guideline:

```text
Functions → actions/verbs
Variables → things/nouns
Booleans  → states/questions
```

## Avoid Shadowing Built-ins

Using this:

```python
def print_summary(str, stock_list):
```

shadows Python's built-in `str`.

A clearer contract is:

```python
def print_summary(
    summary_title: str,
    stock_list: list[Stock],
) -> None:
```

## Remove Redundant and Dead Code

This was redundant:

```python
save_stock = True

while True:
    save_stock = True
```

The outer assignment was never meaningfully used before being overwritten.

An old line such as:

```python
"""stocks_analyzed.append(stock)"""
```

is not a comment; it is an unused string expression. Old implementations should normally be deleted because Git already preserves history.

## Type Hints

General syntax:

```python
def function_name(parameter: ParameterType) -> ReturnType:
```

Examples relevant to Atlas:

```python
ticker: str
current_price: float
number_of_shares: int
is_watchlist: bool
stock: Stock
stocks: list[Stock]
file_path: Path
```

A function returning no useful value uses:

```python
-> None
```

Example:

```python
def check_yes_no_input(prompt_message: str) -> bool:
    ...
    return user_input == "yes"
```

## Type Hints Are Not Runtime Enforcement

Type hints primarily communicate contracts and improve readability, IDE assistance, static analysis, and maintainability.

Standard Python does not normally enforce an annotation such as:

```python
name: str
```

at runtime.

Runtime validation is a separate concern and becomes more important later when Atlas handles external/API data.

## Container Types

```python
stock_list: list
```

says only that the value is a list.

```python
stock_list: list[Stock]
```

also communicates what the list contains.

Other examples:

```python
tickers: list[str]
prices: list[float]
stocks: list[Stock]
```

At the current Atlas stage, simple annotations such as `-> dict` are acceptable where making the dictionary type highly specific would add unnecessary complexity.

## Optional Values

A function that genuinely may return either an object or nothing can use:

```python
def find_stock(ticker: str) -> Stock | None:
```

`Stock | None` means either a `Stock` object or `None`.

Do not add `None` unless it is actually part of the function's contract.

## Stock Type-Hint Direction

```python
class Stock:
    def __init__(
        self,
        ticker: str,
        company_name: str,
        current_price: float,
        purchase_price: float,
        number_of_shares: int,
        is_watchlist: bool,
    ) -> None:
        ...
```

Business methods can expose their return contracts:

```python
def total_invested(self) -> float:
def market_value(self) -> float:
def profit_loss(self) -> float:
def profit_loss_percentage(self) -> float:
def investment_rating(self) -> str:
def position_status(self) -> str:
```

`self` does not need an ordinary parameter annotation.

## Automation Principle

Do not spend engineering time manually policing formatting that tools can handle.

Ruff can automate many mechanical issues, while the developer remains responsible for:
- naming
- architecture
- function responsibility
- business behavior
- useful type contracts
- unnecessary complexity

## Final Quality Gate

```text
ruff format app tests
1 file reformatted, 9 files left unchanged

ruff check app tests
All checks passed!

python -m pytest
21 passed in 0.16s
```

Git diff review found no logic/business-behavior change.

## Key Takeaways

- Automate repetitive formatting and linting.
- Understand fixes rather than blindly applying unsafe transformations.
- Use intention-revealing names.
- Remove dead and redundant code.
- Avoid shadowing built-ins.
- Type hints describe contracts but normally do not enforce runtime types.
- Prefer useful specificity such as `list[Stock]`.
- Use `-> None` for functions that do not return a useful value.
- Use `Stock | None` only when `None` is genuinely possible.
- Ruff complements tests; it does not replace them.

## Lesson Result

**Lesson 14 — Ruff, Clean Code & Type-Hint Quality: COMPLETE**

**Next:** Lesson 15 — Phase 1 Integration & Refactoring
