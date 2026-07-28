# Lesson 8 - Refactoring Project Atlas with Classes

**Status:** ✅ Completed

---

# Objective

Refactor Project Atlas from a procedural application into an object-oriented application by introducing a production Stock class.

Instead of passing numerous variables between functions, all stock-related data and behavior now belong to a single Stock object.

This is the first major architectural improvement to Project Atlas.

---

# Project Impact

🟢 Production Project Atlas

This lesson introduced the first production model used by Project Atlas.

Changes were committed to the project repository.

---

# Topics Covered

## Why Refactor?

Previously Project Atlas stored stock information as individual variables.

Example:

- ticker
- company_name
- current_price
- purchase_price
- number_of_shares
- is_watchlist

These values were passed between many functions.

This became difficult to maintain as the project grew.

---

## Creating the Stock Class

Created:

app/models/stock.py

The Stock class became the central representation of a stock investment.

Attributes

- ticker
- company_name
- current_price
- purchase_price
- number_of_shares
- is_watchlist

---

## Business Logic Inside the Object

Moved calculations into methods.

Implemented:

- total_invested()
- market_value()
- profit_loss()
- profit_loss_percentage()
- investment_rating()
- position_status()

Each Stock object now calculates its own investment metrics.

---

## Method Reuse

Methods were designed to reuse other methods.

Example

profit_loss()

uses

market_value()

and

total_invested()

instead of duplicating calculations.

position_status()

uses

profit_loss()

instead of recalculating values.

This reinforces the principle of code reuse.

---

## Returning Objects

Previously

stock_profile()

returned only the stock ticker.

Now

stock_profile()

returns a complete Stock object.

This allows every function in the application to access all investment information through one object.

---

## Refactoring print_stock_report()

Previously

print_stock_report()

required more than ten parameters.

Now

print_stock_report()

accepts only one parameter.

Example

print_stock_report(stock)

The report accesses object properties and methods directly.

---

## Managing Collections of Objects

Project Atlas now stores Stock objects.

Example

stocks_analyzed = []

↓

append(stock)

↓

for stock in stocks_analyzed

This prepares the project for future Portfolio management.

---

## Bug Fixes

Several issues were discovered and corrected during testing.

Fixed

✓ Incorrect profit/loss percentage calculation

✓ Break-even position incorrectly classified as LOSS

✓ IntelliSense not recognizing Stock objects

✓ Function return type updated

✓ Object list typing improved

---

## Testing Performed

Verified

✓ Profit scenario

✓ Loss scenario

✓ Break-even scenario

✓ Large percentage gain

✓ Exception handling still working

✓ Multiple stock session

✓ Session summary

PASS

---

# Engineering Concepts Learned

Object-Oriented Design

Single Responsibility Principle

Business Logic vs Presentation

Method Reuse

Returning Objects

Collections of Objects

Type Hints (Introduction)

IntelliSense and Static Analysis

---

# Current Project Structure

app/

├── main.py

├── models/

│   ├── __init__.py

│   └── stock.py

└── minitasks/

    └── stock_profile.py

---

# Lessons Learned

Objects should own their own business logic.

Presentation should remain outside the object whenever practical.

Methods should reuse existing methods instead of duplicating calculations.

Returning complete objects creates a far more maintainable architecture than returning individual values.

---

# Git

Committed

Lesson 8: Refactor stock analysis using Stock model

---

# Mentor Feedback

Strengths

✓ Excellent understanding of object-oriented programming

✓ Successfully converted procedural code into production OOP

✓ Good separation of responsibilities

✓ Correct method decomposition

✓ Proper object reuse

✓ Correct debugging process

✓ Strong testing discipline

Areas for Future Growth

- Learn object relationships
- Portfolio class
- Composition
- Dataclasses
- Serialization
- JSON conversion

---

# Lesson Status

✅ Completed

Mentor Score

10 / 10