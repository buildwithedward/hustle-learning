# src/senior_python_day1/strict_demo.py
from collections.abc import Callable, Iterable
from functools import wraps
from typing import ParamSpec, TypeVar, cast

P = ParamSpec("P")
R = TypeVar("R")

def timed(fn: Callable[P, R]) -> Callable[P, R]:
    """Decorator that preserves the wrapped function's signature.

    Without ParamSpec, mypy --strict would lose argument types on `wrapper`,
    and every caller of a @timed function would see (*args: Any, **kwargs: Any).
    With ParamSpec, the wrapped signature is preserved end-to-end.
    """
    @wraps(fn)
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        # ...timing logic elided...
        return fn(*args, **kwargs)
    return wrapper

@timed
def compute_total(prices: Iterable[float], tax_rate: float = 0.0) -> float:
    return sum(prices) * (1 + tax_rate)

# `cast` — escape hatch for the rare case the checker can't follow your logic.
# Use sparingly. A `cast` is a promise to the checker, not a runtime conversion.
def parse_id(raw: object) -> int:
    if not isinstance(raw, str) or not raw.isdigit():
        raise ValueError(f"not an int: {raw!r}")
    return int(raw)

# Run the checker from the project root:
#   uv run mypy --strict src/
# Expected output: "Success: no issues found in N source files"