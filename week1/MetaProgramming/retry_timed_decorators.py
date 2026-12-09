"""
=============================================================================
 @retry and @timed DECORATORS FOR ROBUST API CALLS
=============================================================================
Requirements covered:
  * @timed  -> logs how long the call took (even when it fails)
  * @retry  -> retries a failing call, 3 attempts in total by default
  * Demo functions whose output is saved as evidence (see bottom of file)

Run:  python retry_timed_decorators.py
"""

import functools
import logging
import random
import time

# One logger for everything, with a timestamp so the log is good evidence.
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)-7s | %(message)s",
    datefmt="%H:%M:%S",
)
log = logging.getLogger("api")


# =============================================================================
# @timed - measure and log execution time
# =============================================================================
def timed(func):
    """Log how long `func` takes. The time is logged on success AND failure."""

    @functools.wraps(func)  # keep the original name/docstring of `func`
    def wrapper(*args, **kwargs):
        start = time.perf_counter()  # precise clock for measuring durations
        try:
            return func(*args, **kwargs)
        finally:
            # `finally` runs whether the function returned or raised, so the
            # execution time is always logged.
            elapsed = time.perf_counter() - start
            log.info("%s took %.4f s", func.__name__, elapsed)

    return wrapper


# =============================================================================
# @retry - try again when the call fails
# =============================================================================
# This decorator takes ARGUMENTS (attempts, delay, ...), so there are three
# nested functions:
#     retry(...)      -> receives the settings, returns `decorator`
#     decorator(func) -> receives the function, returns `wrapper`
#     wrapper(...)    -> runs in place of the function on every call
# That is why it is used as  @retry(attempts=3)  with parentheses.
def retry(attempts=3, delay=0.5, backoff=2.0, exceptions=(Exception,)):
    """
    Retry the decorated function if it raises one of `exceptions`.

    attempts   total number of tries (default 3)
    delay      seconds to wait before the 2nd try
    backoff    multiplier applied to the delay after each failure
               (0.5s, 1.0s, 2.0s ... = exponential backoff)
    exceptions only these exception types trigger a retry
    """

    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            wait = delay
            for attempt in range(1, attempts + 1):
                try:
                    result = func(*args, **kwargs)
                    if attempt > 1:
                        log.info("%s succeeded on attempt %d/%d",
                                 func.__name__, attempt, attempts)
                    return result
                except exceptions as exc:
                    log.warning("%s failed on attempt %d/%d: %s: %s",
                                func.__name__, attempt, attempts,
                                type(exc).__name__, exc)
                    if attempt == attempts:
                        log.error("%s gave up after %d attempts",
                                  func.__name__, attempts)
                        raise  # re-raise the LAST error to the caller
                    time.sleep(wait)   # pause, then try again
                    wait *= backoff    # wait longer next time

        return wrapper

    return decorator


# =============================================================================
# DEMO: simulated API calls
# =============================================================================
# Stacking order matters:
#     @timed        <- outer: measures the WHOLE thing, all retries + sleeps
#     @retry(...)   <- inner: wraps the raw function
# Swap them if you want the time of each single attempt instead.

call_counter = {"flaky": 0}


class APIError(Exception):
    """Pretend network/API failure."""


@timed
@retry(attempts=3, delay=0.2)
def fetch_ok(user_id):
    """Always works."""
    time.sleep(0.05)  # pretend network latency
    return {"id": user_id, "name": "Alice"}


@timed
@retry(attempts=3, delay=0.2)
def fetch_flaky(user_id):
    """Fails on the first 2 calls, works on the 3rd."""
    call_counter["flaky"] += 1
    time.sleep(0.05)
    if call_counter["flaky"] < 3:
        raise APIError("503 Service Unavailable")
    return {"id": user_id, "name": "Bob"}


@timed
@retry(attempts=3, delay=0.2)
def fetch_always_fails(user_id):
    """Never works -> all 3 attempts are used, then the error is raised."""
    time.sleep(0.05)
    raise APIError("500 Internal Server Error")


@timed
@retry(attempts=3, delay=0.1, exceptions=(ConnectionError,))
def fetch_bad_input(user_id):
    """ValueError is NOT in `exceptions`, so it is NOT retried."""
    raise ValueError("user_id must be positive")


def main():
    print("\n--- 1. Success on first try ---")
    print("result:", fetch_ok(1))

    print("\n--- 2. Fails twice, succeeds on attempt 3 ---")
    print("result:", fetch_flaky(2))

    print("\n--- 3. Fails every time: 3 attempts, then raises ---")
    try:
        fetch_always_fails(3)
    except APIError as e:
        print("caught after retries:", e)

    print("\n--- 4. Non-retryable error: raised immediately ---")
    try:
        fetch_bad_input(-1)
    except ValueError as e:
        print("caught immediately:", e)

    # -------------------------------------------------------------------------
    # VALIDATION: prove the rules with assertions
    # -------------------------------------------------------------------------
    print("\n--- Validation ---")
    calls = {"n": 0}

    @retry(attempts=3, delay=0)
    def always_fail():
        calls["n"] += 1
        raise APIError("boom")

    try:
        always_fail()
    except APIError:
        pass
    assert calls["n"] == 3, f"expected 3 attempts, got {calls['n']}"
    print("PASS: failing call was attempted exactly 3 times")

    with_logs = []

    class Capture(logging.Handler):
        def emit(self, record):
            with_logs.append(record.getMessage())

    handler = Capture()
    log.addHandler(handler)

    @timed
    def quick():
        return 42

    quick()
    log.removeHandler(handler)
    assert any("quick took" in m and " s" in m for m in with_logs)
    print("PASS: execution time was logged")

    assert fetch_ok.__name__ == "fetch_ok"
    print("PASS: functools.wraps kept the original function name")


if __name__ == "__main__":
    main()
