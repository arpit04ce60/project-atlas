# Lesson 5 - Function Design & Refactoring

**Status:** ✅ Completed

---

# Objective

Learn how to design reusable functions and refactor an existing application into smaller, focused components without changing its behavior.

Rather than simply writing functions, this lesson focused on designing software.

---

# Topics Covered

## Function Design

A well-designed function should perform one responsibility.

Examples:

- Collect input
- Perform calculations
- Determine ratings
- Print reports

Each function should have a clear purpose.

---

## Parameters

Functions receive information through parameters.

Examples:

- current_price
- purchase_price
- number_of_shares
- allow_zero

Using parameters allows the same function to be reused in multiple situations.

---

## Return Values

Functions return information back to the caller.

Project Atlas now returns:

- Investment metrics
- Investment rating
- Position status
- Stock ticker

instead of performing every task inside a single function.

---

## Tuple Unpacking

Learned how Python can return multiple values.

Example:

```python
(
    total_invested,
    current_value,
    profit_loss,
    profit_loss_percentage,
) = calculate_investment_metrics(...)
```

Tuple unpacking improves readability by assigning descriptive variable names.

---

## Function Decomposition

The original stock_profile() function was split into specialized functions.

Created:

- calculate_investment_metrics()
- calculate_investment_rating()
- calculate_position()
- print_stock_report()

Each function now performs one responsibility.

---

## Single Responsibility Principle (SRP)

Applied one of the most important software engineering principles.

Each function should:

- Have one responsibility
- Be easy to understand
- Be easy to test
- Be reusable

---

# Project Atlas Improvements

Project Atlas architecture now looks like:

main()

↓

run_atlas()

↓

stock_profile()

↓

calculate_investment_metrics()

↓

calculate_investment_rating()

↓

calculate_position()

↓

print_stock_report()

---

# Refactoring

The application behavior did not change.

Only the internal structure improved.

This demonstrated one of the most important software engineering skills:

Refactoring.

---

# New Concepts Learned

- Function decomposition
- Parameters
- Return values
- Tuple unpacking
- Single Responsibility Principle
- Refactoring

---

# Testing Performed

## Profit scenario

PASS

---

## Loss scenario

PASS

---

## Break-even scenario

PASS

---

## Multiple stock analysis

PASS

---

## Session summary

PASS

---

# Mentor Feedback

Strengths

✓ Excellent understanding of function decomposition

✓ Good use of reusable functions

✓ Proper tuple unpacking

✓ Correct separation between calculations and presentation

✓ Improved readability

✓ Good architectural thinking

Areas for Future Growth

- Continue improving software architecture
- Learn exception handling
- Learn object-oriented programming
- Replace groups of related variables with objects (later lessons)

---

# Files Updated

app/main.py

app/minitasks/stock_profile.py

---

# Git Commit

Suggested:

Lesson 5: Refactor stock analysis into reusable functions

---

# Key Takeaways

This lesson marked the transition from learning Python syntax to learning software engineering.

Project Atlas is now organized into reusable, maintainable functions that clearly separate responsibilities.

This architecture will become the foundation for APIs, databases, AI models, and autonomous agents later in the roadmap.

---

# Lesson Status

✅ Completed

Mentor Score

10 / 10