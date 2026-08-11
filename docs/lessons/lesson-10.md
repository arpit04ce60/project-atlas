# Lesson 10 - Python Project Architecture

---

# Objective

Learn how professional Python applications are structured and refactor Project Atlas from a collection of Python files into a modular, production-quality application.

By the end of this lesson you will understand:

- Modules
- Packages
- Imports
- __init__.py
- Absolute vs Relative Imports
- Dependency Direction
- Circular Imports
- Separation of Concerns
- Project Architecture

---

# Why Project Architecture Matters

Writing Python code is only part of software engineering.

As applications grow, code organization becomes more important than writing individual functions.

Imagine Project Atlas one year from now.

```
35 Python files

8 AI Agents

Financial APIs

Databases

LLMs

Vector Database

MCP

FastAPI

Docker
```

Would everything belong inside one file?

Obviously not.

Architecture exists to organize software so that it remains understandable and maintainable as it grows.

---

# Single Responsibility Principle (SRP)

Every module should have one primary responsibility.

Bad

```
main.py

- User Input
- Calculations
- Database
- Printing
- APIs
- Reports
```

Good

```
stock.py

↓

Stock Model
```

```
stock_input.py

↓

Collect User Input
```

```
stock_report.py

↓

Print Reports
```

```
main.py

↓

Application Flow
```

Every file answers one question.

---

# Modular Programming

A large application should be composed of many small modules.

Benefits

- Easier to understand
- Easier to test
- Easier to reuse
- Easier to maintain
- Easier to extend

Professional AI applications are built from many small modules working together.

---

# Module

A module is simply one Python file.

Examples

```
stock.py

portfolio.py

database.py
```

Nothing more.

---

# Package

A package is a folder containing related modules.

Example

```
models/

    stock.py

    portfolio.py
```

Another example

```
reports/

    stock_report.py

    portfolio_report.py
```

Packages organize related responsibilities.

---

# Project Atlas Before Refactoring

```
main.py

↓

stock_profile()

↓

Everything happened here
```

Responsibilities were mixed.

- Input
- Validation
- Object creation
- Reporting

---

# Project Atlas After Refactoring

```
main.py

↓

collect_stock_input()

↓

Stock()

↓

print_stock_report()

↓

Session Summary
```

Each module now owns one responsibility.

---

# Final Project Structure

```
project-atlas/

app/

    models/

        stock.py

    input/

        stock_input.py

    reports/

        stock_report.py

    main.py

docs/

tests/
```

This structure is scalable and production-ready.

---

# Dependency Direction

Current dependency graph

```
                main.py

              /         \

             ↓           ↓

    stock_input.py   stock_report.py

             \         /

              \       /

                 Stock
```

Dependencies flow toward the domain model.

The Stock class knows nothing about:

- Terminal Input
- Printing
- Reports
- Main Program

This keeps the business model reusable.

---

# Main Orchestrator

main.py should not perform calculations.

Instead it coordinates the application.

```
collect_stock_input()

↓

Stock

↓

print_stock_report()

↓

Repeat

↓

Session Summary
```

The orchestrator coordinates work.

Other modules perform work.

---

# Imports

Importing a class

```python
from app.models.stock import Stock
```

Read from right to left.

```
Stock

↓

stock.py

↓

models

↓

app
```

---

# Module vs Class Import

Import module

```python
import app.models.stock
```

Usage

```python
app.models.stock.Stock(...)
```

Import class

```python
from app.models.stock import Stock

stock = Stock(...)
```

Project Atlas uses explicit class imports because they are cleaner.

---

# Wildcard Imports

Avoid

```python
from stock import *
```

Problems

- Namespace pollution
- Name collisions
- Difficult to understand dependencies

Instead use

```python
from app.models.stock import Stock

from app.reports.stock_report import print_stock_report
```

Explicit imports are preferred.

---

# __init__.py

Purpose

Marks a directory as a package.

Current Project Atlas

```
models/

    __init__.py

    stock.py
```

Currently our __init__.py files remain empty.

Later they may expose public APIs for packages.

---

# Absolute Imports

Project Atlas uses

```python
from app.models.stock import Stock
```

Benefits

- Easy to read
- Easy to trace
- Consistent
- Preferred for large applications

---

# Relative Imports

Example

```python
from ..models.stock import Stock
```

Relative imports work but become harder to read in larger projects.

Project Atlas will primarily use absolute imports.

---

# Running the Application

Instead of

```bash
python app/main.py
```

Project Atlas uses

```bash
python -m app.main
```

This executes the application within the package hierarchy and ensures imports resolve correctly.

---

# Circular Imports

Bad Design

```
stock.py

↓

stock_report.py

↓

stock.py
```

This creates a circular dependency.

Possible error

```
ImportError

cannot import name ...

from partially initialized module
```

Correct solution

Reconsider the architecture.

Moving imports inside functions should only be a last resort.

---

# Package Boundaries

Each package owns one responsibility.

```
models/

↓

Business Objects
```

```
input/

↓

Console Input
```

```
reports/

↓

Presentation
```

Keeping responsibilities separated reduces coupling.

---

# Architecture Principles Learned

- Single Responsibility Principle
- Modular Programming
- Separation of Concerns
- Dependency Direction
- Explicit Imports
- Package Organization
- Orchestration
- Clean Project Structure

---

# Project Atlas Improvements

Lesson 10 transformed Atlas from a simple Python project into a modular software application.

Major improvements

- Stock model isolated
- User input isolated
- Reporting isolated
- Clean application orchestration
- Professional package structure
- Explicit imports
- Production-ready organization

---

# Best Practices

✔ Small focused modules

✔ Explicit imports

✔ Absolute imports

✔ Business logic inside models

✔ Presentation outside models

✔ Keep main.py small

✔ Avoid circular imports

✔ Keep responsibilities separate

✔ Organize by feature, not file size

---

# Common Mistakes

❌ One giant main.py

❌ Wildcard imports

❌ Circular imports

❌ Business logic inside report functions

❌ User input inside models

❌ Premature folder creation

❌ Mixing responsibilities

---

# Lesson Summary

After completing this lesson you should understand:

✅ Modules

✅ Packages

✅ Imports

✅ __init__.py

✅ Absolute Imports

✅ Relative Imports

✅ Dependency Direction

✅ Circular Imports

✅ Package Design

✅ Python Project Architecture

Most importantly, you transformed Project Atlas into a professionally structured Python application that is ready to grow into an AI engineering platform.