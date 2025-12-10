# src/expense.py
from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional

DATE_FORMAT = "%Y-%m-%d"

@dataclass
class Expense:
    amount: float
    category: str
    date: str  # store as YYYY-MM-DD string
    description: str = ""
    id: Optional[int] = field(default=None)

    def __post_init__(self):
        # Validate amount
        try:
            self.amount = float(self.amount)
        except (TypeError, ValueError):
            raise ValueError("Amount must be a number.")

        # Validate date format
        try:
            datetime.strptime(self.date, DATE_FORMAT)
        except ValueError:
            raise ValueError(f"Date must be in {DATE_FORMAT} format (YYYY-MM-DD).")

        # Normalize category and description
        self.category = str(self.category).strip().title()
        self.description = str(self.description).strip()

    def to_row(self):
        """Return list row for CSV writing"""
        return [self.id if self.id is not None else "", self.date, self.category, f"{self.amount:.2f}", self.description]

    @classmethod
    def from_row(cls, row):
        """
        row expected: [id, date, category, amount, description] or [date, category, amount, description]
        Be tolerant of older CSV layout that might not have id.
        """
        if len(row) == 5:
            id_val = row[0].strip() or None
            return cls(amount=row[3], category=row[2], date=row[1], description=row[4], id=int(id_val) if id_val else None)
        elif len(row) == 4:
            return cls(amount=row[2], category=row[1], date=row[0], description=row[3])
        else:
            raise ValueError("CSV row has unexpected format.")

    def __str__(self):
        return f"{self.date} | {self.category}: ₹{self.amount:.2f} - {self.description}"
