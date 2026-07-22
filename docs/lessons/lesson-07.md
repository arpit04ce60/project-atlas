# Lesson 7 - Introduction to Object-Oriented Programming

**Status:** ✅ Completed

---

# Objective

Learn the fundamentals of Object-Oriented Programming (OOP) by creating and using classes and objects.

This lesson focused on understanding why OOP exists and how it helps organize software by combining data and behavior into reusable objects.

---

# Project Impact

🟡 Practice Only

This lesson used a temporary practice file (`stockclass.py`) to learn OOP concepts.

No changes were made to the Project Atlas application.

The practice file should not be committed to GitHub and can be deleted after the lesson.

---

# Topics Covered

## What is Object-Oriented Programming?

Object-Oriented Programming organizes software around objects rather than separate variables and functions.

An object contains:

- Data (Attributes)
- Behavior (Methods)

Example:

Stock

Attributes

- ticker
- current_price
- number_of_shares

Methods

- market_value()
- is_large_position()
- stock_report()

---

## Classes

A class is a blueprint used to create multiple objects.

Example:

```python
class Stock:
```

Objects created from the blueprint:

- NVIDIA
- Google
- Apple
- TSM

Each object stores its own independent data.

---

## Objects

Created multiple Stock objects.

Example:

```python
nvidia = Stock(...)
google = Stock(...)
apple = Stock(...)
```

Each object maintains its own state while sharing the same behavior.

---

## Constructors

Introduced:

```python
__init__()
```

The constructor initializes a newly created object.

Learned how object attributes are assigned using:

```python
self.attribute
```

---

## The self Keyword

Learned that:

```python
self
```

represents the current object.

Each object has its own copy of:

- ticker
- current_price
- number_of_shares

---

## Methods

Created methods inside the class.

Implemented:

- market_value()
- is_large_position()
- stock_report()

Methods operate directly on an object's own data.

---

## Method Reuse

Learned that methods should call other methods instead of duplicating logic.

Example:

```python
is_large_position()
```

uses

```python
market_value()
```

instead of recalculating the value.

This demonstrates code reuse and the Single Responsibility Principle.

---

## Collections of Objects

Created a list containing multiple Stock objects.

```python
stocks = [
    nvidia,
    google,
    apple,
    tsm
]
```

Processed every object using:

```python
for stock in stocks:
    stock.stock_report()
```

This pattern forms the foundation for managing portfolios and collections of financial assets.

---

# Engineering Concepts

This lesson introduced one of the biggest shifts in software engineering:

Thinking in terms of objects instead of isolated functions.

Rather than passing many related variables between functions, objects keep both data and behavior together.

This approach improves:

- Maintainability
- Readability
- Reusability
- Scalability

---

# Testing Performed

Verified:

- Multiple Stock objects
- Constructor initialization
- Attribute access
- Market value calculation
- Large position determination
- Iterating through a list of Stock objects

PASS

---

# Key Takeaways

A Stock is no longer just a collection of unrelated variables.

It is now an object capable of performing operations on itself.

This way of thinking forms the foundation for modern Python frameworks and future AI engineering work.

---

# Files Created

Practice only:

stockclass.py

(Not committed)

---

# Git

No commit required.

This lesson was a standalone practice exercise.

---

# Mentor Feedback

Strengths

✓ Good understanding of classes and objects

✓ Correct use of constructors

✓ Proper use of self

✓ Good separation of behavior into methods

✓ Correct reuse of methods

✓ Successfully managed a collection of objects

Areas for Future Growth

- Refactor Project Atlas to use real Stock objects
- Learn encapsulation
- Learn inheritance
- Learn composition
- Understand object relationships

---

# Lesson Status

✅ Completed

Mentor Score

10 / 10