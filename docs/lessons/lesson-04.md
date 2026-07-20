# Lesson 4 - Loops & Multi-Stock Analysis

**Status:** ✅ Completed

---

# Objective

Transform Project Atlas from a single-stock analysis program into a professional application capable of analyzing multiple stocks during one execution.

By the end of this lesson, Project Atlas can:

- Analyze multiple stocks without restarting
- Repeat tasks using loops
- Validate user input with reusable functions
- Store analyzed stock tickers
- Display a session summary

---

# Topics Covered

## While Loops

Learned how `while` loops repeatedly execute code while a condition remains true.

Examples covered:

- while condition
- while True
- Infinite loops
- Controlled repetition

---

## break

Learned how `break` immediately exits the nearest loop.

Used when the user chooses not to analyze additional stocks.

---

## continue

Learned how `continue` skips the remaining code in the current iteration and restarts the loop.

Used in validation functions to repeatedly prompt the user until valid input is entered.

---

## for Loops

Introduced `for` loops for iterating through collections.

Used to display all analyzed stock tickers during the session summary.

---

## Lists

Introduced Python lists.

Learned:

- Creating empty lists
- append()
- len()
- Iterating through lists

Project Atlas now stores every analyzed ticker during the application session.

---

# Project Atlas Improvements

Project Atlas now supports:

- Multiple stock analysis
- Session management
- Reusable validation functions
- Session summary
- Currency formatting
- Percentage formatting
- Professional console output

---

# Validation Improvements

Refactored validation into reusable functions.

Functions created:

- check_user_text_input()
- check_user_float_input()
- check_user_integer_input()
- check_yes_no_input()

Validation now includes:

- Empty text rejection
- Negative number rejection
- Purchase price must be greater than zero
- Number of shares must be greater than zero
- Yes/No validation with automatic retry

---

# Session Management

Created:

run_atlas()

Responsibilities:

- Execute multiple stock analyses
- Store analyzed tickers
- Ask whether to continue
- Display final session summary

---

# Lists Used

Created:

```python
stocks_analyzed = []
```

Added ticker symbols using:

```python
stocks_analyzed.append(ticker)
```

Displayed session summary using:

```python
for ticker in stocks_analyzed:
    print(f"- {ticker}")
```

---

# New Concepts Learned

- while
- while True
- break
- continue
- for
- Lists
- append()
- len()
- Function reuse

---

# Testing Performed

## Scenario 1

Single stock analysis

PASS

---

## Scenario 2

Multiple stock analysis

PASS

---

## Scenario 3

Invalid Yes/No response

Program repeatedly requested valid input.

PASS

---

## Scenario 4

Invalid numeric values

Program correctly rejected invalid values.

PASS

---

## Scenario 5

Session summary

Program displayed:

- Number of stocks analyzed
- List of analyzed tickers

PASS

---

# Mentor Feedback

Strengths

✓ Excellent modular design

✓ Proper use of reusable validation functions

✓ Good separation of responsibilities

✓ Correct use of while loops

✓ Correct use of break

✓ Correct use of continue

✓ Correct use of lists

✓ Professional console formatting

Areas for Future Improvement

- Return Boolean values directly from yes/no validation
- Continue improving function naming
- Introduce docstrings
- Refactor calculations into dedicated functions (Lesson 5)

---

# Files Updated

app/main.py

app/minitasks/stock_profile.py

---

# Git Commit

Suggested:

Lesson 4: Add loops and multi-stock analysis

---

# Key Takeaways

Project Atlas evolved from analyzing a single stock to operating as a reusable console application capable of processing multiple investments in one execution.

This lesson introduced the concept of application flow control and laid the foundation for future refactoring and software architecture improvements.

---

# Lesson Status

✅ Completed

Mentor Score

10 / 10