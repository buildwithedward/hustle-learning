from datetime import datetime
from decimal import Decimal
from typing import Literal, Annotated
from pydantic import BaseModel, Field, EmailStr, ConfigDict, field_validator


OrderStatus = Literal["pending", "paid", "shipped", "cancelled", "refunded"]


class LineItem(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")

    sku: Annotated[str, Field(min_length=1, max_length=64)]
    quantity: Annotated[int, Field(gt=0, le=999)]
    unit_price: Annotated[Decimal, Field(gt=0, max_digits=10, decimal_places=2)]

    @property
    def line_total(self) -> Decimal:
        return self.quantity * self.unit_price


class Order(BaseModel):
    model_config = ConfigDict(extra="forbid")

    id: int
    customer_email: EmailStr
    status: OrderStatus
    items: list[LineItem]
    created_at: datetime

    @field_validator("items")
    @classmethod
    def validate_items(cls, items: list[LineItem]) -> list[LineItem]:
        if not items:
            raise ValueError("Order must have at least one line item")
        return items
    

    @property
    def total_amount(self) -> Decimal:
        return sum((item.line_total for item in self.items), Decimal("0"))


# --- Demo ---
if __name__ == "__main__":
    raw = {
        "id": 4711,
        "customer_email": "edward@example.com",
        "status": "paid",
        "items": [
            {"sku": "BOOK-1", "quantity": 2, "unit_price": "19.99"},
            {"sku": "PEN-7",  "quantity": 1, "unit_price": "4.50"},
        ],
        "created_at": "2026-05-01T10:30:00Z",
    }
    order = Order.model_validate(raw)            # parses + validates in one call
    print(order.model_dump_json(indent=2))
    print(f"total = {order.total_amount}")               # Decimal('44.48')

    # Failure modes — Pydantic raises ValidationError with structured field paths
    try:
        Order.model_validate({**raw, "status": "REFUNDED"})
    except Exception as e:
        print(type(e).__name__, e)               # ValidationError — status not in Literal