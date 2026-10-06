# Lesson 18 - Authentication, API Boundaries, and Data Validation

## Status
Completed - Phase 2: Financial Data Engineering

## Objective
Learn how a Python application safely authenticates to an external market-data provider, handles HTTP failures, converts provider-specific responses into an Atlas-friendly contract, and validates external data at the application boundary.

Twelve Data was used as a learning experiment. It has not been integrated into the Atlas application.

## Secrets and configuration
The API key was stored in `.env` and loaded with `python-dotenv`.

```python
load_dotenv()
api_key = os.getenv("TWELVE_DATA_API_KEY")
```

Missing configuration fails explicitly. `.env` is ignored by Git, while `.env.example` documents `TWELVE_DATA_API_KEY=` without containing a secret.

A development key exposed through an exception URL was rotated, demonstrating that query-string secrets can leak through logs and tracebacks.

## Authenticated API request
The experiment used `httpx` to call the Twelve Data `/quote` endpoint with the symbol and API key as parameters. `response.raise_for_status()` handles HTTP failures, while `response.json()` parses the provider response.

Key distinction: HTTP success does not prove that returned financial data has the correct schema, types, or domain values.

## Provider boundary
Provider-specific details should remain isolated:

```text
Atlas
  -> market-data boundary
  -> Twelve Data-specific request/response handling
  -> external provider
```

For example, Twelve Data's `close` field is mapped to the Atlas-friendly field `price`.

## Pydantic preview
A structured quote model was introduced:

```python
class MarketQuote(BaseModel):
    symbol: str
    price: float = Field(gt=0)
    volume: int = Field(ge=0)
    percent_change: float
```

The API function returns `MarketQuote` rather than a generic dictionary.

Pydantic can coerce compatible provider strings such as `"41.92"` into a float and `"26394062"` into an integer, while rejecting values such as `"hello"` for an integer field.

## Type validation vs domain validation
A value may be the correct Python type but still be financially invalid.

Rules used:
- price > 0
- volume >= 0
- percent_change may be negative, zero, or positive

A negative percentage change is valid because a stock can decline.

## Experiment vs integration
This work remains under `experiments/twelve_data/`.

An experiment proves concepts and supports learning. An integration means the Atlas application actually depends on the capability and requires architecture and production testing decisions. We will keep this terminology precise.

## Dependencies added
- `python-dotenv`
- `pydantic`

`uv.lock` was updated accordingly.

## Quality gate
- Ruff issue fixed and file formatted.
- `.env` confirmed ignored by Git.
- Existing regression suite: 33/33 tests passing.
- Lesson 18 committed and pushed using the lesson-number commit convention.

## Deliberately deferred
This was only a Pydantic preview. Strict mode, custom validators, aliases, serialization, nested models, and deeper schema design remain for the dedicated Pydantic portion of Phase 2.

Twelve Data was not promoted into Atlas application code.

## Key lessons
1. Never commit API secrets.
2. Missing configuration should fail explicitly.
3. HTTP success and data validity are separate concerns.
4. External provider formats should be isolated behind a boundary.
5. Normalize provider-specific names before exposing data to the application.
6. Python type hints alone do not perform runtime validation.
7. Pydantic can parse compatible external types and reject invalid ones.
8. Type validation and domain validation are different.
9. Invalid external data should be stopped near the boundary.
10. Experiments should not be described as production integrations.
