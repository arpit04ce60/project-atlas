# Lesson 16 — Phase 1 Capstone

## Project Atlas — AI Investment Research Platform

## Status
**Completed**

Phase 1 — Python & Software Engineering is now **16/16 lessons complete (100%)**.

---

## Lesson Goal

The Phase 1 capstone tested whether Project Atlas could be extended using the Python and software-engineering concepts learned throughout Phase 1 without relying on step-by-step implementation instructions.

The capstone feature was **portfolio-level performance analysis**: identify the best-performing and worst-performing stocks from the persisted portfolio and present those results through the CLI.

---

## Architecture Decision

A key design question was where portfolio-wide calculations should live.

The final responsibility split is:

```text
Stock
 ├── total_invested()
 ├── market_value()
 ├── profit_loss()
 ├── profit_loss_percentage()
 ├── investment_rating()
 └── position_status()

Portfolio
 ├── stocks
 ├── best_performing_stocks()
 └── worst_performing_stocks()

stock_storage.py
 └── persistence / JSON responsibilities

stock_report.py
 └── presentation responsibilities

main.py
 └── application orchestration
```

`Stock` owns behavior for one investment position. `Portfolio` owns behavior requiring comparison across multiple positions. Storage remains responsible for persistence, reports remain responsible for presentation, and `main.py` coordinates the workflow.

---

## Portfolio Model

A new model was introduced:

```text
app/models/portfolio.py
```

The `Portfolio` object receives a collection of `Stock` objects:

```python
class Portfolio:
    def __init__(self, stocks: list[Stock]) -> None:
        self.stocks = stocks
```

### Best-performing stocks

The method determines the maximum profit/loss percentage and returns every stock matching it:

```python
best_percentage = max(
    stock.profit_loss_percentage()
    for stock in self.stocks
)

best_stocks = [
    stock
    for stock in self.stocks
    if stock.profit_loss_percentage() == best_percentage
]
```

### Worst-performing stocks

The same design is used with `min()` for the worst performers.

### Return contract

The methods return `list[Stock]` rather than one ticker, percentage, tuple, or optional Stock.

This supports:

- empty portfolio → `[]`
- one winner → `[stock]`
- tied winners → `[stock1, stock2, ...]`

This keeps the return type consistent and preserves the complete Stock objects for callers that need additional information.

---

## Python Concepts Reinforced

### List comprehensions

During the capstone, a gap in Phase 1 coverage was identified and corrected: list comprehensions had not previously been taught explicitly.

General form:

```python
result = [
    item
    for item in collection
    if condition
]
```

Example with Stock objects:

```python
profitable_stocks = [
    stock
    for stock in stock_list
    if stock.profit_loss_percentage() > 0
]
```

Mental model:

```text
[what_to_add for item in collection if condition]
```

### Generator expressions

Generator expressions were introduced for operations that can consume values directly without first constructing a complete list:

```python
best_percentage = max(
    stock.profit_loss_percentage()
    for stock in stock_list
)
```

Conceptually:

```text
List comprehension → creates a list
Generator expression → produces values as the consumer requests them
```

### Set comprehensions

Set comprehensions were used in tie tests where ordering was not part of the contract:

```python
assert {stock.ticker for stock in best_stocks} == {"AAPL", "GOOGL"}
```

This verifies membership without incorrectly requiring a particular list order.

---

## Tie Handling

The initial API returned a single best-performing `Stock`. During design review, the possibility of equal-performing positions was considered.

The API was intentionally changed from a singular result to:

```python
def best_performing_stocks(self) -> list[Stock]:
```

and:

```python
def worst_performing_stocks(self) -> list[Stock]:
```

Tests use a third non-tied stock to ensure the implementation genuinely identifies only the tied winners/losers rather than passing because every stock has the same return.

---

## Application Integration

Persisted JSON data continues through the existing storage layer and is reconstructed into `Stock` objects.

The final integration flow is:

```text
JSON
 ↓
stock_retrieve_data()
 ↓
dictionaries
 ↓
dict_to_stock()
 ↓
list[Stock]
 ↓
Portfolio(stocks_saved)
 ↓
portfolio analysis
 ↓
print_portfolio_report()
 ↓
CLI
```

`main.py` remains an orchestrator rather than taking ownership of portfolio calculations or report formatting.

---

## Reporting Layer

A new function was added:

```python
def print_portfolio_report(portfolio: Portfolio) -> None:
```

It asks the `Portfolio` model for best/worst performers and formats the resulting Stock objects for the CLI.

The report also handles an empty portfolio without crashing.

---

## New pytest Concept — capsys

The capstone introduced pytest's built-in `capsys` fixture.

`capsys` captures output written through `print()` so CLI/reporting behavior can be tested.

Example:

```python
def test_example(capsys):
    print("Hello")

    captured = capsys.readouterr()

    assert "Hello" in captured.out
```

Important distinction:

- `captured.out` → standard output
- `captured.err` → standard error

`capsys` does not need to be imported. Pytest injects it when the test declares `capsys` as a parameter.

---

## Risk-Based Testing

The capstone deliberately avoided testing every possible formatting character or chasing 100% coverage.

Portfolio tests cover the important behavioral risks:

- normal best performer
- normal worst performer
- empty portfolio for best performer
- empty portfolio for worst performer
- tied best performers
- tied worst performers

Reporting tests cover:

- populated portfolio output
- empty portfolio output

The report tests verify meaningful content rather than exact decorative formatting, reducing brittle tests.

Final automated suite:

```text
33 tests passed
```

---

## Manual Integration Testing

The CLI was also tested end-to-end against persisted portfolio data.

The manual test demonstrated:

- persisted JSON was reconstructed into Stock objects
- Portfolio was created from saved state
- tied best performers were displayed
- tied worst performers were displayed
- choosing not to update an existing stock left the persisted portfolio unchanged

This was important because a green unit-test suite alone does not prove that the full application workflow is wired correctly.

---

## Quality Gate

Before commit, the capstone passed:

```text
Ruff formatting     → clean
Ruff linting        → clean
pytest              → 33/33 passed
manual CLI smoke    → passed
staged diff review  → passed
```

The pre-commit review also caught and removed unrelated changes caused by manual testing and formatting, including runtime JSON changes, log entries, old lesson-document formatting, temporary minitask files, and Python cache files.

This reinforced an important Git principle:

> A commit should contain the intended logical change, not everything that happens to be modified in the working directory.

---

## Engineering Lessons From the Capstone

1. Put behavior on the object that owns the concept.
2. `main.py` should orchestrate rather than accumulate business logic.
3. Return domain objects when callers may need more than one attribute.
4. Define empty-state and tie behavior as part of the API contract.
5. A passing test proves only what its assertions actually verify.
6. Green tests are regression evidence, not automatic proof of correctness.
7. Use risk-based tests rather than maximizing test count.
8. Manual smoke tests remain useful at integration boundaries.
9. Review staged diffs before committing.
10. Keep commits free of runtime artifacts and unrelated formatting changes.

---

## Known Future Consideration

Tie detection currently compares floating-point percentage values directly:

```python
stock.profit_loss_percentage() == best_percentage
```

That is acceptable for the current Phase 1 implementation. Financial numeric precision will be revisited as Atlas develops its Financial Data Engineering layer rather than prematurely introducing additional numeric abstractions during this capstone.

---

# Phase 1 Result

## Python & Software Engineering — COMPLETE

Project Atlas now has a structured Python foundation covering:

- environment and Python fundamentals
- variables and data types
- operators and conditional logic
- loops
- functions
- object-oriented programming
- Git and professional workflow
- modules and packages
- application architecture
- file handling and JSON persistence
- exception handling
- pytest
- logging
- Ruff and clean-code practices
- type hints
- integration/refactoring
- Phase 1 capstone engineering

## Next Phase

**Phase 2 — Financial Data Engineering**

Topics include REST APIs, HTTP, JSON, authentication, SQL, PostgreSQL, Pandas, Pydantic, and financial-data processing.

The objective is to begin replacing manually entered/static data with real financial-data pipelines while preserving the architecture and engineering discipline established in Phase 1.
