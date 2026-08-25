# Lesson 11 - File Handling, JSON & Persistence

---

# Objective

Learn how Project Atlas can persist stock data between application runs using files and JSON.

By the end of this lesson you should understand:

- File handling with `with open()`
- Read and write modes
- JSON objects `{}` vs arrays `[]`
- `json.dump()` and `json.load()`
- Serialization and deserialization
- Converting `Stock` objects to dictionaries
- Reconstructing `Stock` objects from dictionaries
- Read → Modify → Write persistence
- Multiple-stock persistence
- Duplicate detection and stock updates
- `FileNotFoundError`
- `json.JSONDecodeError`
- Session state vs persistent state
- File paths with `pathlib`
- Externalized configuration
- Configuration vs secrets
- `.env` vs `.env.example`

---

# Why Persistence Matters

Before Lesson 11, Project Atlas could analyze stocks only while the program was running.

```text
Run Atlas
    ↓
Analyze NVDA
    ↓
Exit program
    ↓
NVDA is forgotten
```

A real application must remember data after the process ends.

After Lesson 11:

```text
Run Atlas
    ↓
Analyze stocks
    ↓
Save JSON
    ↓
Exit
    ↓
Run Atlas later
    ↓
Previously saved stocks still exist
```

This is **persistence**.

---

# JSON Mental Model

JSON primarily uses two container structures.

## Object — `{}`

Use an object when the data represents one thing with named properties.

```json
{
    "ticker": "NVDA",
    "company_name": "NVIDIA"
}
```

Python equivalent: a dictionary.

## Array — `[]`

Use an array when the data represents a collection of items.

```json
{
    "stocks": [
        {"ticker": "NVDA"},
        {"ticker": "GOOGL"}
    ]
}
```

Mental shortcut:

```text
{} = one structured object / dictionary
[] = collection / list
```

---

# Why `metrics` Was an Object

During the JSON exercise, metrics were represented as:

```json
"metrics": {
    "total_investment": 1000,
    "market_value": 23459
}
```

because `metrics` represents one structured group containing named values.

For Project Atlas, we ultimately decided not to persist calculated metrics yet.

---

# Source Data vs Derived Data

A major design decision was deciding what Atlas should store.

## Source data

Values supplied by the user:

```text
ticker
company_name
current_price
purchase_price
number_of_shares
is_watchlist
```

## Derived data

Values Atlas can calculate from source data:

```text
total_invested
market_value
profit_loss
profit_loss_percentage
investment_rating
position_status
```

We persist the source data and calculate derived values when needed.

```text
Stored source data
       ↓
Stock object
       ↓
methods calculate derived values
```

This avoids unnecessary duplication and reduces the chance that stored calculated values become inconsistent with the source data.

---

# Serialization

Serialization means converting in-memory data into a representation that can be stored or transmitted.

A Python `Stock` object is converted as:

```text
Stock object
    ↓
Python dictionary
    ↓
JSON
```

Pattern:

```python
def stock_to_dict(stock: Stock) -> dict:
    return {
        "ticker": stock.ticker,
        "company_name": stock.company_name,
        "current_price": stock.current_price,
        "purchase_price": stock.purchase_price,
        "number_of_shares": stock.number_of_shares,
        "is_watchlist": stock.is_watchlist,
    }
```

Mental model:

```text
Stock → dict = prepare object data for serialization
```

---

# Deserialization

Deserialization is the reverse process.

```text
JSON
    ↓
Python dictionary
    ↓
Stock object
```

Pattern:

```python
def dict_to_stock(stock_dict: dict) -> Stock:
    return Stock(
        stock_dict["ticker"],
        stock_dict["company_name"],
        stock_dict["current_price"],
        stock_dict["purchase_price"],
        stock_dict["number_of_shares"],
        stock_dict["is_watchlist"],
    )
```

The restored value becomes a real `Stock` object again, so its behavior is restored too:

```python
restored_stock.market_value()
restored_stock.profit_loss()
```

---

# Full Round Trip

```text
Stock
  ↓
stock_to_dict()
  ↓
dict
  ↓
json.dump()
  ↓
JSON file
  ↓
json.load()
  ↓
dict
  ↓
dict_to_stock()
  ↓
Stock
```

---

# `with open()`

Use a context manager for files:

```python
with open(file_path, "r", encoding="utf-8") as file:
    ...
```

Python automatically closes the file when the block finishes, including when an exception occurs.

---

# File Modes

## Read mode — `"r"`

```python
with open(file_path, "r") as file:
    ...
```

Used to read existing data.

## Write mode — `"w"`

```python
with open(file_path, "w") as file:
    ...
```

Used to write data.

Important:

```text
"w" overwrites existing file contents.
```

This is why blindly writing one stock at a time would destroy previously saved stocks.

---

# `json.dump()`

`json.dump()` serializes Python data and writes it directly to an open file.

```python
with open(file_path, "w") as file:
    json.dump(stock_data, file, indent=4)
```

```text
Python dictionary/list
        ↓
json.dump()
        ↓
JSON file
```

`indent=4` makes the JSON human-readable.

---

# `json.load()`

`json.load()` reads JSON from an open file and converts it into Python data.

```python
with open(file_path, "r", encoding="utf-8") as file:
    stock_data = json.load(file)
```

```text
JSON file
    ↓
json.load()
    ↓
Python dictionary/list
```

---

# Why We Did Not Use Append Mode

A tempting idea for multiple stocks is to append another JSON object directly to the file.

That can easily create invalid JSON.

Atlas instead uses:

```text
READ
  ↓
MODIFY
  ↓
WRITE
```

```text
JSON file
    ↓
json.load()
    ↓
{"stocks": [...]}
    ↓
append/update Python list
    ↓
json.dump()
    ↓
complete valid JSON document
```

This is the **Read → Modify → Write** pattern.

---

# Multiple Stock Persistence

Atlas stores stocks under one root object:

```json
{
    "stocks": [
        {
            "ticker": "NVDA",
            "company_name": "NVIDIA"
        },
        {
            "ticker": "GOOGL",
            "company_name": "Alphabet"
        }
    ]
}
```

Mental model:

```text
root object {}
    ↓
"stocks"
    ↓
array []
    ↓
many stock objects {}
```

---

# Duplicate Detection and Updates

Atlas should not create a second persistent record every time the same ticker is analyzed.

```text
New stock
    ↓
Check saved stocks
    ↓
Ticker exists?
   /        \
 No         Yes
 ↓           ↓
save       ask user whether to update
             ↓
          replace existing record
```

Important architecture decision:

> Storage detects data state; the orchestrator/input layer handles the user's decision.

Storage should not ask terminal questions.

---

# Separation of Responsibilities

During Lesson 11 we briefly created a bad dependency:

```text
storage
   ↓
input
```

because storage was asking the user whether to update a ticker.

We corrected it.

```text
                    main.py
                 /     |      \
                ↓      ↓       ↓
             input   storage  reports
                \      |
                 \     ↓
                   Stock
```

Responsibilities:

```text
stock_input.py
→ obtain and validate user input

stock_storage.py
→ read/write/check persisted stock data

stock_report.py
→ presentation

stock.py
→ business object and behavior

main.py
→ orchestrate application flow
```

This keeps storage reusable when Atlas later uses FastAPI, a web UI, tests, or AI agents.

---

# Session State vs Persistent State

## Session state

```python
stocks_analyzed = []
```

exists in memory only while Atlas is running.

```text
Stocks analyzed in this session: 2
- SMCI
- MU
```

## Persistent state

The JSON file survives application restarts.

```text
Total stocks saved in your portfolio: 15
- NVDA
- GOOGL
- AVGO
...
```

```text
Session state
→ What happened during this execution?

Persistent state
→ What does Atlas remember across executions?
```

Analyzing a stock does not necessarily mean its persistent record was changed.

---

# Important State Bug We Fixed

Originally `save_stock` could survive from one loop iteration into the next.

```text
NVDA exists
    ↓
user says NO to update
    ↓
save_stock = False
    ↓
next stock is META
    ↓
META is new
    ↓
save_stock is STILL False
    ↓
META incorrectly not saved
```

Fix:

```python
while True:
    save_stock = True
    ...
```

Lesson:

> State should live only as long as the decision it represents.

---

# Exception Handling for Persistence

## `FileNotFoundError`

```text
Application starts
    ↓
data file does not exist yet
```

For a first run this can be normal.

Recovery:

```python
current_dict = {"stocks": []}
```

## `json.JSONDecodeError`

```text
file exists
    ↓
contents are invalid/corrupted JSON
```

Silently treating corrupted investment data as empty could cause data loss.

Safer behavior:

```python
except json.JSONDecodeError:
    print("File is corrupted, please correct the file")
    raise
```

Key engineering lesson:

> Exception handling is not about catching everything. Decide what recovery behavior is safe for each failure mode.

---

# Missing File vs Corrupt File

```text
FileNotFoundError
→ no persistent data exists yet
→ initialize safely

JSONDecodeError
→ persistent data exists but cannot be trusted
→ stop and investigate
```

---

# Hard-Coded File Path Problem

Originally Atlas repeated:

```text
data/test_data.json
```

in multiple places.

If the filename changed, every occurrence had to be updated, and different modules could accidentally point to different files.

This is a hard-coded configuration / magic-value problem.

---

# Externalized Configuration

Atlas moved the data-file setting into configuration:

```properties
data.file=data/test_data.json
```

Conceptually:

```text
config.properties
       ↓
data.file
       ↓
main.py
       ↓
storage functions
```

Storage receives the path rather than deciding the application's file location itself.

---

# `pathlib` and `BASE_DIR`

Atlas resolves the configured relative path against the project root:

```python
BASE_DIR = Path(__file__).resolve().parent.parent

stock_file_path = BASE_DIR / configs.get("data.file").data
```

Example:

```text
/home/ashah/pythonprojects/project-atlas
+
data/test_data.json
=
/home/ashah/pythonprojects/project-atlas/data/test_data.json
```

For `Path` objects, `/` joins path components.

---

# Configuration vs Secrets

## Normal configuration

Examples:

```text
data/stocks.json
request_timeout=30
environment=development
```

## Secrets

Examples:

```text
OpenAI API key
financial API key
database password
access token
```

Secrets should not be hard-coded into source code or committed to Git.

---

# `.env`

During local development, real secrets are often stored in a local `.env` file.

```text
OPENAI_API_KEY=real-secret
DATABASE_PASSWORD=real-secret
```

Rule:

```text
.env → local only → .gitignore
```

We did not add fake API-secret plumbing in Lesson 11 because Atlas does not need it yet. We will implement it when a real API requires it.

---

# `.env.example`

A repository can safely contain:

```text
.env.example
```

Example:

```text
OPENAI_API_KEY=
DATABASE_PASSWORD=
```

It documents required variables without exposing credentials.

```text
.env.example → GitHub ✅
.env         → GitHub ❌
```

---

# Project Atlas Persistence Architecture

```text
                         main.py
                            │
            ┌───────────────┼────────────────┐
            ↓               ↓                ↓
      stock_input.py  stock_storage.py  stock_report.py
            │               │                │
            └───────────────┼────────────────┘
                            ↓
                         Stock
                            │
                            ↓
                     data JSON file
```

Storage responsibilities:

```text
Stock → dict
dict → Stock
check existing stock
save/update stock
retrieve saved stocks
```

---

# Project Atlas Before Lesson 11

```text
User enters stock
      ↓
Stock object
      ↓
Analysis/report
      ↓
Program exits
      ↓
Data disappears
```

# Project Atlas After Lesson 11

```text
User enters stock
      ↓
Stock object
      ↓
Analysis/report
      ↓
Stock → dict
      ↓
check persistent state
      ↓
save/update JSON
      ↓
Program exits

NEXT RUN

JSON
 ↓
load saved stocks
 ↓
dict → Stock
 ↓
Atlas remembers portfolio
```

---

# Cheat Sheet

## Open a file

```python
with open(file_path, "r", encoding="utf-8") as file:
    ...
```

## Read JSON

```python
data = json.load(file)
```

## Write JSON

```python
json.dump(data, file, indent=4)
```

## Stock → dictionary

```python
stock_dict = stock_to_dict(stock)
```

## Dictionary → Stock

```python
stock = dict_to_stock(stock_dict)
```

## Empty portfolio structure

```python
{"stocks": []}
```

## Missing file

```python
except FileNotFoundError:
    current_dict = {"stocks": []}
```

## Corrupt JSON

```python
except json.JSONDecodeError:
    raise
```

## Project-root-relative path

```python
BASE_DIR = Path(__file__).resolve().parent.parent
stock_file_path = BASE_DIR / configured_relative_path
```

---

# Common Mistakes

❌ Writing one stock with `"w"` without first preserving existing data

❌ Trying to append arbitrary JSON objects to a JSON document

❌ Persisting every calculated value when it can be derived safely

❌ Treating a corrupted file as an empty portfolio and overwriting it

❌ Letting storage code ask terminal questions

❌ Mixing session state with persistent state

❌ Allowing `save_stock` state to leak into the next loop iteration

❌ Repeating hard-coded file paths throughout the application

❌ Assuming `${BASE_DIR}` in a properties file automatically knows about a Python variable

❌ Committing real secrets in `.env`

---

# Best Practices Learned

✔ Use `with open()` for file resources

✔ Keep JSON structurally valid

✔ Serialize and deserialize explicitly

✔ Persist source-of-truth data

✔ Recalculate derived data

✔ Use Read → Modify → Write for structured JSON

✔ Treat exceptions according to their risk

✔ Keep storage independent from presentation/input

✔ Separate session state from persistent state

✔ Centralize configuration

✔ Resolve relative paths reliably

✔ Keep secrets outside source control

✔ Prefer the simplest architecture that solves the current problem

---

# Interview Perspective

### What is serialization?

Converting in-memory data into a representation that can be stored or transmitted.

### What is deserialization?

Reconstructing usable program data or objects from a stored representation.

### Why not directly append to a JSON file?

JSON is a structured document. Arbitrarily appending another object can make it invalid. Atlas loads the document, modifies the Python structure, and writes the complete structure back.

### Why use `with open()`?

It manages the file resource safely and automatically closes it after the block.

### Why distinguish `FileNotFoundError` from `JSONDecodeError`?

A missing file can be a normal first-run condition. Corrupt JSON means existing data may be damaged, so silently overwriting it can cause data loss.

### Why keep storage separate from user input?

It reduces coupling and allows persistence to be reused from FastAPI, web applications, tests, or AI agents.

### What is the difference between session and persistent state?

Session state exists only during the current process. Persistent state survives process termination and can be restored later.

### Why externalize configuration?

It removes duplicated magic values from application code and allows settings to change without modifying storage logic.

---

# Knowledge Checks Completed

You correctly identified:

```text
{} → structured object / dictionary
[] → collection / list
```

You also correctly distinguished:

```text
config.properties
→ normal configuration

.env
→ real local secrets

.env.example
→ safe documentation committed to GitHub
```

You also correctly reasoned that corrupted persistent investment data should not simply be overwritten.

---

# Lesson Summary

After completing Lesson 11 you should understand:

✅ File handling  
✅ `with open()`  
✅ Read/write modes  
✅ JSON structure  
✅ `json.dump()`  
✅ `json.load()`  
✅ Serialization  
✅ Deserialization  
✅ Source vs derived data  
✅ Multiple-record persistence  
✅ Read → Modify → Write  
✅ Duplicate detection  
✅ Updating persisted records  
✅ Missing-file handling  
✅ Corrupt-file protection  
✅ Session vs persistent state  
✅ Storage-layer responsibility  
✅ File paths with `pathlib`  
✅ Externalized configuration  
✅ Configuration vs secrets  

Most importantly, Project Atlas now remembers investment data across application runs.

This is the first real persistence layer in Project Atlas. It is intentionally file-based and simple.

Later phases will replace or extend this approach with PostgreSQL when Atlas begins storing larger amounts of real financial data.
