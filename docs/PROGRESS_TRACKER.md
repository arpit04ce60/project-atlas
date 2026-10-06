# Project Atlas — Progress Tracker

## Current status
- **Phase 1 — Python & Software Engineering:** COMPLETE (16/16 lessons).
- **Phase 2 — Financial Data Engineering:** IN PROGRESS.
- **Latest fully completed lesson:** Lesson 18.
- **Current lesson:** Lesson 19 — SQL fundamentals, hands-on exercises done; final quality checks and commit/push pending.
- **Last verified regression baseline:** 33 passing tests after Lesson 18. Lesson 19 test results not yet provided.

## Phase 2 roadmap
- [x] Lesson 17 — REST APIs, HTTP, JSON (SEC EDGAR experiment)
- [x] Lesson 18 — Authentication, secrets, provider boundary, Pydantic preview (Twelve Data experiment)
- [ ] Lesson 19 — SQL fundamentals and SQLite (**learning objectives met; closeout pending**)
- [ ] Lesson 20 — PostgreSQL
- [ ] Pandas
- [ ] Pydantic — dedicated deeper lesson
- [ ] Financial Data Processing

## Lesson 17 — Completed
- SEC EDGAR Company Facts API with `httpx`, status handling, nested JSON, financial period filtering, duplicate-filing selection and sorting.
- Dependency management through `pyproject.toml` and `uv.lock`.
- XBRL taxonomy complexity deliberately deferred.

## Lesson 18 — Completed
- Twelve Data `/quote` experiment with `.env`, `.env.example`, ignored secrets, `python-dotenv`, error handling and Pydantic `MarketQuote`.
- Data mapping and validation at the external provider boundary; **not integrated into Atlas application**.
- Ruff clean and 33/33 regression tests passing at Lesson 18 closeout.

## Lesson 19 — Closeout pending
- Relational tables `companies` and `market_quotes`, PK/FK, uniqueness, nullability and `ON DELETE RESTRICT`.
- Queries: `SELECT`, `WHERE`, `INNER JOIN`, `GROUP BY`, `HAVING`, `MAX`, `MIN`, `AVG`, `COUNT`, `ORDER BY`.
- SQLite in-memory experiment: `experiments/sql_lite/sql_queries.py`.
- FK enforcement with `PRAGMA foreign_keys = ON`.
- Confirmed invalid company ID 6 triggers `IntegrityError`.
- Transaction exercise observed **12 rows before rollback → 9 committed rows afterward**, showing uncommitted changes were undone.
- Reviewed commit boundaries, `finally` cleanup, SQLite `DECIMAL` limitations and ACID principles.

**Pending quality gate:**
1. Ensure reliable connection cleanup in the final code.
2. Run `uv run ruff check .`, `uv run ruff format --check .`, `uv run pytest -q`, `git diff --check` and `git status --short`.
3. Review staged diff, then commit and push with `Lesson 19: ...` accurate experiment wording.
4. Once verified, mark Lesson 19 complete and update latest completed lesson.

## Atlas product guardrail
Atlas aims to be a **persistent investment-thesis intelligence system**, not a commodity stock chatbot. Preserve evidence provenance, counter-evidence, management-promise tracking, invalidation conditions and decision-relevant monitoring as future differentiators.

Distinguish commodity capabilities, necessary infrastructure and actual differentiators. Keep experimental code separate from production integration until design, validation and testing support promotion.

## Next steps
- **Lesson 20 — PostgreSQL:** persistent relational storage, practical connection and schema work, migration from the SQLite learning model, and data-layer design.
- Then **Pandas → deeper Pydantic → financial data processing** to build the provider → normalize/validate → store → analyze pipeline before LLM engineering.

## Engineering rules
- Favor roadmap-critical implementation over incidental tooling work; timebox distractions.
- Use AI-assisted workflows while understanding and owning the code.
- Run quality gates and review Git changes before sign-off.
- Green regression tests are evidence, not proof of all behavior.
- Preserve `Lesson XX:` commit convention and accurately label experiments versus integration.
