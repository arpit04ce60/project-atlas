# Lesson 19 — SQL Fundamentals and SQLite Transactions

## Status
Core learning exercises completed; **final quality checks and Git commit/push pending**. Phase 2: Financial Data Engineering.

## Objective
Learn relational data modeling, SQL querying, referential integrity, and transaction boundaries through a small Project Atlas financial-data experiment. This is **not yet an integration into the Atlas application**.

## Relational model
- `companies`: stable internal `id` primary key, unique `symbol`, required `name`.
- `market_quotes`: `id` primary key, required `company_id`, `price`, `volume`; `company_id` references `companies(id)`.
- One company can have many quote records. A ticker symbol is a business identifier that may change; an internal ID is stable within the model.
- `ON DELETE RESTRICT` prevents deletion of a referenced company. `CASCADE` and `SET NULL` have different semantics and should be selected intentionally.
- SQLite `VARCHAR(n)` does not enforce length as PostgreSQL does; SQLite `DECIMAL` gives numeric affinity rather than guaranteed exact decimal arithmetic. PostgreSQL `NUMERIC(p,s)` will be addressed next.

## SQL concepts practiced
- `CREATE TABLE`, `INSERT`, parameterized inserts with `executemany()` and `?` placeholders.
- `SELECT`, `WHERE`, `AND`, `INNER JOIN` using company and quote IDs.
- `GROUP BY`, `AVG`, `MAX`, `MIN`, `COUNT`, `HAVING`, `ORDER BY` and aliases.
- `WHERE` filters source rows before grouping; `HAVING` filters aggregate groups.
- Selecting an ungrouped, unaggregated `volume` alongside `MAX(price)` is not generally valid SQL: different rows may hold the maximum price and maximum volume.

Example query written and tested conceptually in the exercise:

```sql
SELECT c.symbol, c.name, MAX(q.price) AS max_quote
FROM companies AS c
INNER JOIN market_quotes AS q ON c.id = q.company_id
WHERE q.price > 350
GROUP BY c.symbol, c.name
ORDER BY max_quote DESC;
```

With the provided sample data, the output was `MSFT 420`, then `GOOGL 360`.

## SQLite practical experiment
Location: `experiments/sql_lite/sql_queries.py` (the user's actual chosen path).

- `sqlite3.connect(":memory:")` creates a database discarded when the connection closes.
- Enable SQLite FK enforcement on each new connection **before** starting a transaction:
  ```python
  connection.execute("PRAGMA foreign_keys = ON")
  ```
- Parameterized SQL avoids constructing statements by interpolating external input.
- Explicitly close connections even when errors occur, using `finally` or appropriate context/resource handling.

## Verified transaction experiment
The user committed nine initial quote rows, inserted three additional rows without committing, and then attempted to insert a quote for nonexistent company ID 6 with FK enforcement enabled.

Observed terminal output:

```text
[('MSFT', 'MICROSOFT', 420), ('GOOGL', 'ALPHABET INC', 360)]
market_quotes count before failing is (12,)
Transaction rolled back: FOREIGN KEY constraint failed
market_quotes count is (9,)
```

Interpretation:
1. The original nine quotes were committed.
2. The connection could read its own three uncommitted inserts (count 12).
3. The invalid foreign key raised `sqlite3.IntegrityError`.
4. `rollback()` undid the three uncommitted quotes but preserved the nine committed rows.

**Important:** An error during a statement does not universally roll back the entire transaction automatically; the code deliberately called `rollback()`. The transaction boundary, not the timing of a `SELECT`, determines what is committed.

## ACID review
- **Atomicity:** transaction changes are committed together or rolled back.
- **Consistency:** constraints/invariants are maintained.
- **Isolation:** concurrent operations have defined visibility/separation.
- **Durability:** committed data survives relevant failures in persistent databases; an in-memory SQLite database does not survive process termination.

## Code review observations
- Prefer explicit commits at logical business-operation boundaries, not incidentally after a JOIN.
- Ensure `connection.close()` executes on both success and failure; query final counts before closing.
- Avoid treating SQLite `DECIMAL` as exact money representation.
- No production schema, provider integration, or PostgreSQL setup has been completed yet.

## Final quality gate — outstanding
Run from the Atlas repo:

```bash
uv run ruff check .
uv run ruff format --check .
uv run pytest -q
git diff --check
git status --short
```

Review staged changes and ensure no secrets, generated data, or accidental unrelated edits. Confirm reliable connection cleanup and expected rollback output. Then commit/push with an accurate message such as:

```text
Lesson 19: Practice SQL joins and SQLite transactions
```

**Next:** Lesson 20 — PostgreSQL persistence and the foundations of the Atlas financial-data layer.
