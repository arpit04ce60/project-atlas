# Lesson 3 - Operators & Conditional Statements

**Status:** ✅ Completed

---

# Objective

Transform Project Atlas from a program that simply stores information into one that can analyze user input and make decisions.

By the end of this lesson, Project Atlas can:

- Calculate investment metrics
- Determine profit or loss
- Calculate profit/loss percentage
- Classify investments
- Validate user input
- Convert user responses into Boolean values

---

# Topics Covered

## Operators

### Arithmetic Operators

- +
- -
- *
- /
- %
- **

Used for:

- Total Investment
- Market Value
- Profit/Loss
- Profit Percentage

---

### Comparison Operators

- >
- <
- >=
- <=
- ==
- !=

Used to compare:

- Current Price vs Purchase Price
- Market Value vs Total Investment

---

### Boolean Logic

Learned:

True

False

Converted:

```python
answer = input(...).lower()
is_watchlist = answer == "yes"
```

Result:

- YES → True
- Yes → True
- yes → True
- NO → False

---

### Conditional Statements

Implemented:

- if
- elif
- else

Used to determine:

- Position
- Investment Rating

---

# Project Atlas Improvements

Project Atlas now calculates:

- Total Investment
- Market Value
- Profit/Loss
- Profit/Loss %
- Position Status
- Investment Rating

---

# Validation Added

Created reusable validation functions.

Functions created:

- check_user_text_input()
- check_user_number_input()
- check_stock_data()

Validation includes:

- Empty text rejection
- Negative number rejection
- Purchase price cannot be zero
- Number of shares cannot be zero
- Watchlist must be "yes" or "no"

---

# Investment Rating Logic

Excellent Investment

Profit ≥ 25%

Good Investment

Profit ≥ 10%

Small Gain

Profit > 0%

Break Even

Profit = 0%

Losing Position

Profit < 0%

---

# Position Logic

Profit

Current Value > Total Investment

Break Even

Current Value == Total Investment

Loss

Current Value < Total Investment

---

# Testing Performed

Scenario 1

Large Profit

Result:
PASS

---

Scenario 2

Large Loss

Result:
PASS

---

Scenario 3

100% Loss

Result:
PASS

---

Scenario 4

Purchase Price = 0

Validation successful.

Program terminated correctly.

PASS

---

Scenario 5

Break Even

Current Price = Purchase Price

Result:

- Break Even
- 0% Profit
- Watchlist False

PASS

---

# Mentor Feedback

Strengths

✓ Good function decomposition.

✓ Professional console formatting.

✓ Strong testing mindset.

✓ Correct use of Booleans.

✓ Input normalization using lower().

✓ Modular code organization.

Areas to Improve

- Use dedicated integer validation for share count.
- Replace sys.exit() with exception handling later.
- Validation functions will be further refactored in future lessons.
- Follow Single Responsibility Principle as Project Atlas grows.

---

# Files Updated

app/main.py

app/minitasks/stock_profile.py

---

# Git Commit

Suggested:

Lesson 3: Add stock analysis using operators and conditional logic

---

# Key Takeaways

By the end of Lesson 3 you understand:

- Arithmetic Operators
- Comparison Operators
- Boolean Logic
- if
- elif
- else
- Input Validation
- Basic Decision Making

Project Atlas can now analyze an investment instead of simply displaying user input.

---

# Lesson Status

✅ Completed

Mentor Score

10 / 10