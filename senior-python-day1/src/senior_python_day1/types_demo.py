from collections.abc import Iterable, Mapping, Sequence
from typing import Final, ClassVar, Literal, Annotated


# Union Syntax 
def find_user(user_id:int) -> dict[str, str] | None:
    return {"id": str(user_id)} if user_id >0 else None


# Literal Types - enum-like behavior
SortOrder = Literal["asc", "desc"]

def list_orders(*, order: SortOrder = "desc", limit: int = 50) -> list[dict[str, int]]:
    assert order in ("asc", "desc")
    return [{"id": i} for i in range(limit)]


print(list_orders(order="asc", limit=10))
# print(list_orders(order="ASC", limit=5)) # throws error due to assertion


# Final — name will not be reassigned
MAX_RETRIES: Final[int] = 3


# ClassVar — class variable, not instance variable
class RateLimiter:
    DEFAULT_BURST: ClassVar[int] = 100 
    requests_remaining: int


# Use abstract collections
def normalize_tags(tags: Iterable[str]) -> list[str]:        # accept any iterable
    return sorted({t.strip().lower() for t in tags if t}) 


# Annotated — add metadata to types
PositiveInt = Annotated[int, "must be positive"]


def discount(percent: PositiveInt) -> float:
    if percent <= 0 or percent >= 100:
        raise ValueError("Percent must be between 0 and 100")
    return percent / 100.0

print(discount(20))
# print(discount(-5)) # raises ValueError