# src/order_service.py
from dataclasses import dataclass
from typing import Dict, List, Any, Tuple

OrderDict = Dict[str, int | bool | None]


# -----------------------------------------------------------------
# DOMAIN MODEL
# -----------------------------------------------------------------

@dataclass
class ProcessedOrder:
    id: int
    status: str
    priority: bool

# -----------------------------------------------------------------
# VALIDARION LAYER
# -----------------------------------------------------------------


class OrderValidate:
    @staticmethod
    def validate(item: Dict[str, Any]) -> Tuple[bool, Dict[str, Any]]:
        """
        Basic validation for required fields
        Returns (true, clean_data) or (False, error_dict)
        """
        # Always ensure ID is preserved
        order_id = item.get("id")

        amount = item.get("amount")

        # Missing amount or invalid amount
        if amount is None or not isinstance(amount, (int, float)):
            return False, {"id": order_id, "status": "error"}
        if amount <= 0:
            return False, {"id": order_id, "status": "error"}

        # Priority defaults to False if missing
        priority = bool(item.get("priority", False))

        # Clean order
        return True, {
            "id": order_id,
            "status": "ok",
            "priority": priority,
        }

# -----------------------------------------------------------------
# SORTING LOGIC
# -----------------------------------------------------------------


def order_by_priotity(results: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Priority orders firts. All other fields reamin untouched.
    """
    return sorted(results, key=lambda x: not x.get("priority", False))

# -----------------------------------------------------------------
# PROCESSOR (Main, entrypoint)
# -----------------------------------------------------------------


def process_orders(items: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Orchestrates the entire flow:
    - validate
    - transform
    - sort
    """
    processed = []
    for item in items:
        ok, data = OrderValidate.validate(item)

        if not ok:
            processed.append(data)
            continue

        # Valid order output
        processed.append({
            "id": data["id"],
            "status": "ok",
            "priority": data["priority"],
        })

    # Rerurn order by priority
    return order_by_priotity(processed)
