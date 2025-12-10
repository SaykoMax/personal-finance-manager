# src/reports.py
from collections import defaultdict
from datetime import datetime
from typing import List, Dict
from src.utils import summarize_by_category, total_and_average
from src.expense import Expense

DATE_FORMAT = "%Y-%m-%d"

def category_summary(expenses: List[Expense]) -> Dict[str, float]:
    return summarize_by_category(expenses)

def monthly_report(expenses: List[Expense], year: int, month: int) -> Dict:
    filtered = [e for e in expenses if datetime.strptime(e.date, DATE_FORMAT).year == year and datetime.strptime(e.date, DATE_FORMAT).month == month]
    total = sum(e.amount for e in filtered)
    by_category = summarize_by_category(filtered)
    avg = total / len(filtered) if filtered else 0.0
    return {
        "year": year,
        "month": month,
        "count": len(filtered),
        "total": total,
        "average": avg,
        "by_category": by_category,
        "items": filtered
    }

def search_expenses(expenses: List[Expense], keyword: str) -> List[Expense]:
    kw = keyword.lower()
    return [e for e in expenses if kw in e.description.lower() or kw in e.category.lower() or kw in e.date]
