# tests/test_order_service.py
from src.order_service import process_orders


def test_ok_basic():
    data = [{"id": 1, "amount": 100}]
    out = process_orders(data)
    assert out[0]["status"] == "ok"


def test_error_amount_zero():
    data = [{"id": 2, "amount": 0}]
    out = process_orders(data)
    assert out[0]["status"] == "error"


def test_invalid_amount_negative():
    data = [{"id": 2, "amount": -1}]
    out = process_orders(data)
    assert out[0]["status"] == "error"


def test_priority_ordering():
    data = [
        {"id": 1, "amount": 100, "priority": False},
        {"id": 2, "amount": 200, "priority": True},
        {"id": 3, "amount": 300, "priority": False},
    ]
    out = process_orders(data)
    assert out[0]["id"] == 2
