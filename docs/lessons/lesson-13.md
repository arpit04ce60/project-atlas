# Project Atlas --- Lesson 13: Logging

## Status

**Completed** --- regression suite: **21 tests passed**.

## 1. Logging vs `print()`

`print()` is primarily user-facing CLI output. Logging records
operational and diagnostic events for developers, support teams,
monitoring systems, and production troubleshooting.

Logs can include timestamps, severity, module names, and messages, and
can be written to files, stdout/stderr, or centralized systems.

## 2. Log Levels

From least to most severe:

``` text
DEBUG → INFO → WARNING → ERROR → CRITICAL
```

-   **DEBUG**: detailed internal tracing.
-   **INFO**: meaningful normal application events.
-   **WARNING**: unexpected condition, but execution can continue.
-   **ERROR**: an operation failed.
-   **CRITICAL**: severe failure that may prevent the application from
    operating.

The configured level is the minimum threshold. `WARNING` therefore emits
WARNING, ERROR, and CRITICAL while suppressing DEBUG and INFO.

## 3. Module Loggers

``` python
import logging
logger = logging.getLogger(__name__)
```

`__name__` identifies the module, such as `app.storage.stock_storage`.
This makes the source of a log event visible.

Individual modules obtain loggers; they should not each configure
application-wide logging.

## 4. Configure Logging Once

Atlas configures logging at startup:

``` python
def configure_logger(configs: Properties):
    log_file_path = resolve_config_path(configs, "log.file")

    log_file_path.parent.mkdir(parents=True, exist_ok=True)

    logging.basicConfig(
        level=logging.INFO,
        filename=log_file_path,
        format="%(asctime)s - %(levelname)s - %(name)s - %(message)s"
    )
```

Central configuration gives consistent levels, formatting, and
destinations and means future changes happen in one place.

## 5. Log Format

``` python
"%(asctime)s - %(levelname)s - %(name)s - %(message)s"
```

-   `asctime`: timestamp
-   `levelname`: severity
-   `name`: logger/module
-   `message`: event message

## 6. INFO vs DEBUG

Detailed internal execution belongs at DEBUG:

``` python
logger.debug("Checking whether ticker exists")
```

Meaningful operational outcomes can be INFO:

``` python
logger.info("%s successfully persisted", stock_input.ticker)
```

This prevents INFO logs from becoming noisy.

## 7. `logger.exception()`

Inside an `except` block:

``` python
except json.JSONDecodeError:
    logger.exception("Stock data file is corrupted")
    raise
```

`logger.exception()` records the contextual message plus the active
exception traceback.

`raise` then propagates the same exception upward. If nothing higher
catches it, that execution terminates with an unhandled exception.

## 8. Recoverable vs Unrecoverable Failures

A missing first-run data file can safely recover:

``` python
except FileNotFoundError:
    current_dict = {"stocks": []}
```

Corrupt investment data should not silently become an empty portfolio
because later writes could destroy recoverable information:

``` python
except json.JSONDecodeError:
    logger.exception("Stock data file is corrupted")
    raise
```

Rule: **if safe recovery is possible, create a valid fallback; otherwise
log context and propagate.**

## 9. Config-Driven Paths

Example configuration:

``` properties
data.file=${BASE_DIR}/data/test_data.json
log.file=${BASE_DIR}/logs/atlas.log
```

Atlas resolves the custom `${BASE_DIR}` placeholder:

``` python
def resolve_config_path(configs: Properties, property_name: str) -> Path:
    base_dir = Path(__file__).resolve().parent.parent
    configured_path = configs.get(property_name).data
    resolved_path = configured_path.replace("${BASE_DIR}", str(base_dir))
    return Path(resolved_path)
```

`jproperties` does not perform this interpolation automatically; Atlas
implements it.

## 10. Log Directory Creation

``` python
log_file_path.parent.mkdir(parents=True, exist_ok=True)
```

`parents=True` creates missing parent directories. `exist_ok=True`
avoids failing when the directory already exists.

## 11. Explicit Dependencies Improve Testing

Storage functions still receive a filepath explicitly:

``` python
stock_save_data(stock_dict, existing_stock, stock_file_path)
```

Tests can therefore inject:

``` python
tmp_path / "stocks.json"
```

instead of touching real portfolio data.

> Explicit dependencies are easier to test than hidden dependencies.

## 12. Configuration Ownership

``` python
def main():
    configs = load_config()
    configure_logger(configs)
    welcome()
    run_atlas(configs)
```

Loading configuration once is primarily about single ownership and
avoiding duplicated configuration logic---not meaningful performance
savings.

`main()` acts as the application's composition root where startup
configuration is assembled.

## 13. Logging Security

Never log API keys, passwords, access tokens, authorization headers, or
unnecessary sensitive personal/financial data.

Bad:

``` python
logger.debug("API key = %s", api_key)
```

Better:

``` python
logger.info("OpenAI client initialized successfully")
```

## 14. Log Rotation

Long-running applications cannot let one log file grow forever. Rotation
produces bounded archived files such as:

``` text
atlas.log
atlas.log.1
atlas.log.2
```

Python provides tools such as `RotatingFileHandler`.

We intentionally did not implement rotation yet because Atlas is
currently a CLI learning application. Production logging architecture
belongs later in the Production AI phase.

## 15. Production Direction

Modern container/cloud applications often use:

``` text
application
   ↓
stdout / stderr
   ↓
container/platform
   ↓
central log collection
   ↓
CloudWatch / Splunk / observability platform
```

Therefore `/var/log` is not a universal production design.

## 16. Current Atlas Logging Flow

``` text
config.properties
      ↓
load_config()
      ↓
resolve_config_path()
      ↓
configure_logger()
      ↓
logs/atlas.log

app modules
      ↓
logging.getLogger(__name__)
```

## 17. Regression Testing

After the logging/configuration changes:

``` bash
python -m pytest
```

Result:

``` text
21 passed
```

Infrastructure refactoring should not silently alter established
application behavior.

## 18. Common Mistakes

-   Configuring `logging.basicConfig()` separately in every module.
-   Logging every internal operation at INFO instead of using DEBUG.
-   Logging secrets.
-   Swallowing unrecoverable exceptions.
-   Replacing user-facing `print()` output just because logging exists.
-   Coupling storage functions directly to global configuration and
    making tests harder.

## 19. Knowledge Check --- What You Should Be Able to Explain

You should now be able to explain:

-   why logging is different from `print()`
-   how severity thresholds work
-   why modules use `logging.getLogger(__name__)`
-   why configuration happens once at startup
-   when DEBUG vs INFO is appropriate
-   what `logger.exception()` adds
-   the difference between catching and propagating an exception
-   why corrupted JSON should not silently become empty data
-   why filepaths remain explicit storage-function parameters
-   what must never be logged
-   why production systems need rotation or centralized log collection

## 20. Completion Checklist

-   [x] Logging vs `print()`
-   [x] DEBUG / INFO / WARNING / ERROR / CRITICAL
-   [x] Logging thresholds
-   [x] `logging.basicConfig()`
-   [x] `logging.getLogger(__name__)`
-   [x] Centralized startup configuration
-   [x] INFO vs DEBUG decisions
-   [x] `logger.exception()` and traceback
-   [x] Exception propagation with `raise`
-   [x] File-based logging
-   [x] Config-driven log paths
-   [x] Automatic log-directory creation
-   [x] Explicit dependencies for testability
-   [x] Secret/sensitive-data hygiene
-   [x] Log rotation concept
-   [x] Production centralized-logging concept
-   [x] Regression suite --- 21 tests passing

# Next Lesson

## Lesson 14 --- Ruff, Clean Code & Type-Hint Quality

Apply automated linting/formatting and a focused clean-code/type-hint
pass to the existing Atlas code, inspect findings before fixing them,
and rerun the regression suite afterward.
