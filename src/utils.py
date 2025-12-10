# src/utils.py
from datetime import datetime
from typing import List, Dict
from src.expense import Expense

DATE_FORMAT = "%Y-%m-%d"

def validate_date(date_str: str) -> str:
    try:
        dt = datetime.strptime(date_str, DATE_FORMAT)
        return dt.strftime(DATE_FORMAT)
    except ValueError:
        raise ValueError("Invalid date. Use YYYY-MM-DD format.")

def validate_amount(amount_str: str) -> float:
    try:
        val = float(amount_str)
        if val < 0:
            raise ValueError("Amount cannot be negative.")
        return val
    except ValueError:
        raise ValueError("Amount must be a positive number.")

def summarize_by_category(expenses: List[Expense]) -> Dict[str, float]:
    summary = {}
    for e in expenses:
        summary[e.category] = summary.get(e.category, 0.0) + e.amount
    return summary

def total_and_average(expenses: List[Expense]) -> Dict[str, float]:
    total = sum(e.amount for e in expenses)
    avg = total / len(expenses) if expenses else 0.0
    return {"total": total, "average": avg}
