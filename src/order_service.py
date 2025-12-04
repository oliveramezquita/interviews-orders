# src/order_service.py
from pydantic import BaseModel, Field, ValidationError, field_validator
from typing import Dict, List, Any


class Order(BaseModel):
    """
    Domain model.
    """

    id: int
    amount: float = Field(..., gt=0)
    priority: bool = False

    @field_validator("amount")
    def validate_amount(cls, v):
        if v <= 0:
            raise ValueError("Amount must be > 0")
        return v


def order_by_priotity(results: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Priority orders firts. All other fields reamin untouched.
    """
    return sorted(results, key=lambda x: not x.get("priority", False))


def process_orders(items: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Main function.
    """

    results = []

    for item in items:
        try:
            order = Order(**item)
            results.append({
                "id": order.id,
                "status": "ok",
                "priority": order.priority
            })
        except ValidationError:
            results.append({
                "id": item.get("id"),
                "status": "error"
            })

    return order_by_priotity(results)
