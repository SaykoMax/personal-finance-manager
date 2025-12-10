# tests/test_expense.py
import pytest
from src.expense import Expense

def test_expense_creation_valid():
    e = Expense(amount="120.5", category="food", date="2024-01-01", description="test")
    assert e.amount == 120.5
    assert e.category == "Food"
    assert e.date == "2024-01-01"

def test_expense_invalid_amount():
    with pytest.raises(ValueError):
        Expense(amount="abc", category="food", date="2024-01-01", description="x")

def test_expense_invalid_date():
    with pytest.raises(ValueError):
        Expense(amount="10", category="misc", date="01-01-2024", description="")
