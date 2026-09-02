# Project Atlas — Progress Tracker

## Current Status

- **Current Phase:** Phase 1 — Python & Software Engineering
- **Completed Lessons:** 14 / 16
- **Phase 1 Progress:** 87.5%
- **Next Lesson:** Lesson 15 — Phase 1 Integration & Refactoring

## Phase 1 — Python & Software Engineering

| Lesson | Topic | Status |
|---|---|---|
| 1 | Environment Setup | ✅ Completed |
| 2 | Variables & Data Types | ✅ Completed |
| 3 | Operators & Conditional Logic | ✅ Completed |
| 4 | Loops & Multi-Stock Analysis | ✅ Completed |
| 5 | Function Design & Refactoring | ✅ Completed |
| 6 | Exception Handling & Defensive Programming | ✅ Completed |
| 7 | OOP Fundamentals | ✅ Completed |
| 8 | Refactoring Atlas with Classes | ✅ Completed |
| 9 | Git & Professional Development Workflow | ✅ Completed |
| 10 | Modules, Packages & Project Architecture | ✅ Completed |
| 11 | File Handling, JSON & Persistence | ✅ Completed |
| 12 | Testing with pytest | ✅ Completed |
| 13 | Logging | ✅ Completed |
| 14 | Ruff, Clean Code & Type-Hint Quality | ✅ Completed |
| 15 | Phase 1 Integration & Refactoring | ⏭️ Next |
| 16 | Phase 1 Capstone | ⬜ Planned |

## Lesson 14 Completion Record

### Ruff / Automated Quality
- Used Ruff for linting and formatting.
- Reviewed lint findings before applying fixes.
- Applied eligible safe fixes.
- Did not blindly enable unsafe fixes.
- Previewed formatting with `ruff format . --check`.
- Scoped formatting to `app` and `tests`.

### Clean Code
- Practiced intention-revealing naming.
- Improved names including `savedstock` → `saved_stock`.
- Identified `stock` as clearer than `stock_input` for a constructed `Stock` object.
- Identified `stock_dict` as clearer than `convert_stock_dict`.
- Avoided shadowing Python's built-in `str`.
- Removed redundant initialization.
- Identified triple-quoted dead code as an unused string rather than a comment.
- Reinforced using Git history instead of retaining obsolete commented-out code.

### Type Hints
- Reviewed parameter and return annotations.
- Covered `str`, `float`, `int`, `bool`, `Stock`, `Path`, and `None`.
- Covered `list[Stock]`.
- Learned that type hints normally describe contracts rather than enforce runtime behavior.
- Covered `Stock | None` for optional results.
- Avoided unnecessary typing complexity at this stage.

### Final Verification

```text
ruff format app tests
1 file reformatted, 9 files left unchanged

ruff check app tests
All checks passed!

python -m pytest
21 passed in 0.16s
```

Git diff review found no logic/business-behavior change.

## Phase 1 Remaining

### Lesson 15 — Phase 1 Integration & Refactoring
Review Atlas as one coherent application, consolidate Phase 1 concepts, remove appropriate learning debt, improve consistency, and verify architecture and behavior before the capstone.

### Lesson 16 — Phase 1 Capstone
Complete and validate the Phase 1 application milestone before progressing to Phase 2 — Financial Data Engineering.

## Next Action

Start **Lesson 15 — Phase 1 Integration & Refactoring**.
