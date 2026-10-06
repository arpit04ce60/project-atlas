# Project Atlas — Lesson 17

## Phase 2 — Financial Data Engineering

### Lesson 17: REST APIs, HTTP & Real Financial Data Ingestion

## Objective
Begin Phase 2 by moving Project Atlas from manually entered/local financial data toward real external financial-data ingestion.

Because REST/HTTP fundamentals were already familiar from prior DevOps experience, the lesson focused on the Python and data-engineering concerns that arise when an application consumes a real financial API.

---

## What We Built
Created an SEC API experiment under:

```text
experiments/sec_api/sec_company_facts.py
```

The experiment calls the SEC EDGAR Company Facts API for Alphabet and processes real XBRL financial data.

```text
SEC Company Facts API
        ↓
httpx HTTP request
        ↓
status/error handling
        ↓
JSON parsing
        ↓
nested dict/list navigation
        ↓
financial-record filtering
        ↓
period identification
        ↓
duplicate filing handling
        ↓
chronologically sorted output
```

## HTTP Integration
Used `httpx` to make a real external request with headers and a timeout.

Concepts reinforced:
- external API requests from Python
- request headers and timeouts
- HTTP status handling
- `response.raise_for_status()`
- `response.json()`

## Nested JSON Mental Model
Core rule:

```text
DICT → access using a key
LIST → access using an index or iterate
```

Once JSON is parsed, the program is working with ordinary Python objects. This was practiced with simplified examples and the real SEC response.

## SEC Financial Records
Important fields examined:
- `start`
- `end`
- `val`
- `accn`
- `fy`
- `fp`
- `form`
- `filed`
- `frame`

A key discovery was that `fy` and `fp` alone are not sufficient to determine the exact economic period represented by a record. `start` and `end` identify the measurement period more directly.

## Annual Record Filtering
Annual revenue records were filtered using:

```python
record["fp"] == "FY" and record["form"] == "10-K"
```

The economic period was represented as:

```python
period = (record["start"], record["end"])
```

## Duplicate Period Handling
A dictionary was used to map each economic period to a selected SEC record:

```text
(start, end) → SEC record
```

When another record appeared for the same period, its `filed` date was compared with the stored record. This made the selection independent of SEC array ordering.

## Explicit Output Ordering
API response ordering was not treated as an application guarantee. Selected periods were explicitly sorted before presentation.

## Real-World Data Quality Lesson
The experiment exposed an important issue: a single XBRL concept may not provide a perfectly continuous financial history.

The lesson intentionally did not expand into a complete XBRL normalization engine.

> Successfully receiving valid JSON does not mean the financial data is automatically complete, normalized, or ready to trust.

Robust normalization will be addressed when required by later Financial Data Processing work.

## Dependency Tooling Modernization
Project Atlas moved from `requirements.txt` as the dependency source of truth to:

```text
pyproject.toml
uv.lock
```

`uv` is now used with the project environment. Dependencies include `httpx`, `jproperties`, `pytest`, and `ruff`.

## Experiment vs Production Code
The SEC implementation remains under `experiments/` intentionally. It preserves the learning exercise without prematurely introducing an SEC client/service into production Atlas architecture.

Generated SEC response data such as `data/store_sec.json` is local/generated data and is not source code.

## Engineering Lessons
- Do not trust API ordering unless guaranteed.
- Separate economic-period identity from filing metadata.
- Choose data structures according to required operations.
- API success does not imply data correctness.
- External financial data requires validation and normalization.
- Keep exploratory code separate from production architecture.
- Review Git diffs and keep commits logically scoped.
- Timebox exploration and protect the roadmap from scope drift.

## Quality Gate

```text
Ruff linting         → clean
pytest baseline      → 33 tests retained
Git diff review      → completed
SEC experiment       → committed
Dependency migration → completed
```

## Lesson 17 Outcome
Lesson 17 established Project Atlas's first real external financial-data ingestion workflow.

```text
Calling an API
      ↓
Parsing JSON
      ↓
Understanding nested structures
      ↓
Filtering financial records
      ↓
Recognizing duplicate/contextual data
      ↓
Applying deterministic selection logic
      ↓
Recognizing normalization requirements
```

This creates the foundation for the remainder of Phase 2 without prematurely turning the first API lesson into a full SEC/XBRL ingestion system.
