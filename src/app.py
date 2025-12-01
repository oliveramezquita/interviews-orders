# src/app.py
import json
from pathlib import Path
from .order_service import process_orders


def load_sample_orders():
    sample_path = Path(__file__).resolve().parent.parent / \
        "data" / "sample_orders.json"
    if sample_path.exists():
        return json.loads(sample_path.read_text())

    return [
        {"id": 1, "amount": 100, "priority": False},
        {"id": 2, "amount": 50, "priority": True},
    ]


def main():
    orders = load_sample_orders()
    result = process_orders(orders)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
