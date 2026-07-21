# Lesson 6 - Exceptions & Defensive Programming

**Status:** ✅ Completed

---

# Objective

Learn how to build software that handles invalid user input gracefully instead of crashing.

This lesson introduced Python exceptions and defensive programming, allowing Project Atlas to recover from expected user mistakes while continuing execution.

---

# Topics Covered

## Runtime Errors

Not all errors happen while writing code.

Some errors occur while the program is running.

Examples:

- User enters text instead of a number
- User enters an invalid decimal
- User enters invalid integer values

These are known as runtime errors.

---

## Exceptions

Python raises an Exception when it encounters an unexpected problem during execution.

Examples:

```python
float("abc")
```

raises

```text
ValueError
```

Without handling exceptions, the program immediately terminates.

---

## try / except

Introduced Python's exception handling mechanism.

```python
try:
    value = float(input())

except ValueError:
    print("Please enter a valid number.")
```

The application now catches expected errors and continues running.

---

## ValueError

Learned why ValueError occurs.

Examples:

```
abc
```

```
12..3
```

```
$
```

```
ten
```

All produce a ValueError when converted to numbers.

---

## Defensive Programming

Professional software assumes users will make mistakes.

Instead of crashing, applications should:

- Detect invalid input
- Display helpful feedback
- Allow the user to retry
- Continue normal execution

Project Atlas now follows this principle.

---

# Project Atlas Improvements

Updated:

- check_user_float_input()
- check_user_integer_input()

Both functions now:

- Catch ValueError
- Display meaningful error messages
- Continue prompting until valid input is received

Existing validation for:

- Negative values
- Zero restrictions

remained unchanged.

---

# Testing Performed

## Float Validation

Tested:

- abc
- ijj
- 12..3
- $657.90
- blank input

PASS

---

## Integer Validation

Tested:

- ten
- abc
- 1.5
- @
- blank input

PASS

---

## Existing Validation

Verified:

- Negative values rejected
- Zero restrictions enforced
- Multiple stock workflow unchanged
- Session summary unchanged

PASS

---

# Engineering Concepts

This lesson introduced one of the most important software engineering principles:

Fail Gracefully.

The application should recover from expected failures whenever possible instead of terminating unexpectedly.

The same pattern will later be used when handling:

- API failures
- Database errors
- File handling errors
- AI model errors
- Network failures

---

# Key Takeaways

A professional application should never crash because a user accidentally entered invalid data.

Exception handling separates normal application logic from error recovery.

Project Atlas is now significantly more resilient and closer to production-quality software.

---

# Files Updated

app/minitasks/stock_profile.py

---

# Git Commit

Suggested:

Lesson 6: Add exception handling and defensive input validation

---

# Mentor Feedback

Strengths

✓ Correct use of try / except

✓ Correct handling of ValueError

✓ Application no longer crashes on invalid input

✓ Existing validation logic preserved

✓ Defensive programming successfully implemented

Areas for Future Growth

- Learn custom exceptions
- Handle external system failures
- Improve logging instead of printing errors
- Separate user interface from business logic

---

# Lesson Status

✅ Completed

Mentor Score

10 / 10