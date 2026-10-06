# Project Atlas — Progress Tracker

## Goal
Become an AI Engineer capable of building production AI applications through Project Atlas — an AI Investment Research Platform.

## Current Status

**Phase 1 — Python & Software Engineering: COMPLETE (16/16 — 100%)**

**Next:** Phase 2 — Financial Data Engineering

---

## Phase 1 — Python & Software Engineering

| Lesson | Topic | Status |
|---|---|---|
| 1 | Environment Setup | ✅ Completed |
| 2 | Variables & Data Types | ✅ Completed |
| 3 | Operators & Conditional Logic | ✅ Completed |
| 4 | Loops / Multi-Stock Processing | ✅ Completed |
| 5 | Function Design & Refactoring | ✅ Completed |
| 6 | Exception Handling | ✅ Completed |
| 7 | Object-Oriented Programming | ✅ Completed |
| 8 | Refactoring Atlas with Classes | ✅ Completed |
| 9 | Git & Professional Git Workflow | ✅ Completed |
| 10 | Modules, Packages & Project Architecture | ✅ Completed |
| 11 | File Handling, JSON & Persistence | ✅ Completed |
| 12 | Testing with pytest | ✅ Completed |
| 13 | Logging | ✅ Completed |
| 14 | Ruff, Clean Code & Type-Hint Quality | ✅ Completed |
| 15 | Phase 1 Integration & Refactoring | ✅ Completed |
| 16 | Phase 1 Capstone — Portfolio Performance Analysis | ✅ Completed |

### Phase 1 Progress

**16 / 16 lessons completed — 100%**

---

## Lesson 16 Capstone Outcome

Implemented a new `Portfolio` domain model for collection-level stock analysis.

Capabilities added:

- best-performing stock analysis
- worst-performing stock analysis
- tie handling
- empty-portfolio handling
- portfolio CLI reporting
- integration with persisted Stock objects

Additional Python/testing concepts learned:

- list comprehensions
- generator expressions
- set comprehensions
- pytest `capsys`
- risk-based reporting tests

Final quality gate:

```text
Ruff formatting     → clean
Ruff linting        → clean
pytest              → 33/33 passed
manual CLI smoke    → passed
staged diff review  → passed
commit/push         → completed
```

---

# Phase 2 — Financial Data Engineering

## Status

**NEXT / NOT STARTED**

Authoritative topics:

- REST APIs
- HTTP
- JSON
- Authentication
- SQL
- PostgreSQL
- Pandas
- Pydantic
- Financial Data Processing

### Phase 2 Objective

Move Project Atlas from primarily manually entered/local financial data toward reliable external financial-data ingestion and processing.

The Phase 1 architecture remains the foundation. New data-engineering components should be introduced deliberately rather than replacing working boundaries without reason.

---

# Future Phases

## Phase 3 — LLM Engineering

- OpenAI Responses API
- Prompt Engineering
- Structured Outputs
- Tool Calling
- Function Calling
- LLM Evaluation
- Guardrails
- AI Application Design
- LLM Best Practices

## Phase 4 — RAG

- Embeddings
- Vector Databases
- Chunking
- Retrieval
- RAG Pipelines
- SEC Filings
- Earnings Call Transcripts

## Phase 5 — Agentic AI & MCP

- Tool Calling Workflows
- Single Agent Design
- LangGraph
- Multi-Agent Systems
- MCP
- External Tool Integration
- Agent Memory
- Agent Planning
- Agent Orchestration

## Phase 6 — Production AI

- FastAPI
- Docker
- AWS
- Authentication
- CI/CD
- Monitoring
- Observability
- AI Evaluation
- Deployment
- Production Operations

---

# Project Engineering Principles

- Learn core concepts deeply rather than copying implementations.
- Keep Project Atlas production-oriented and differentiated.
- Protect the authoritative roadmap from unnecessary scope drift.
- Use AI-assisted development deliberately while retaining engineering ownership.
- Keep business logic, persistence, presentation, and orchestration responsibilities separated.
- Test according to risk rather than chasing arbitrary coverage percentages.
- Treat a green test suite as regression evidence, not proof that all behavior is correct.
- Use manual/integration validation where automated tests do not fully exercise application wiring.
- Review diffs before commits and keep commits logically scoped.
- Introduce agents only where agentic behavior genuinely adds value.
- Re-evaluate fast-moving AI technologies when their phase is reached rather than adopting tools solely because they appear in an older roadmap.

---

## Current Transition Point

**Phase 1 is complete.**

The next Project Atlas study session begins **Phase 2 — Financial Data Engineering**, starting with the API/HTTP/data-ingestion foundation required to bring real financial information into Atlas.
