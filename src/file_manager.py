# src/file_manager.py
import csv
import os
import shutil
from typing import List
from pathlib import Path
from src.expense import Expense

CSV_HEADER = ["ID", "Date", "Category", "Amount", "Description"]

class FileManager:
    def __init__(self, filepath: str = "src/data/expenses.csv"):
        self.filepath = Path(filepath)
        self.filepath.parent.mkdir(parents=True, exist_ok=True)
        if not self.filepath.exists():
            # create file with header
            with open(self.filepath, "w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(CSV_HEADER)

    def load_expenses(self) -> List[Expense]:
        expenses = []
        with open(self.filepath, newline="", encoding="utf-8") as f:
            reader = csv.reader(f)
            header = next(reader, None)
            for row in reader:
                if not row or all(not cell.strip() for cell in row):
                    continue
                try:
                    exp = Expense.from_row(row)
                    expenses.append(exp)
                except Exception as e:
                    # skip malformed row but log to console
                    print(f"Warning: skipping malformed row {row}: {e}")
        return expenses

    def save_expenses(self, expenses: List[Expense]) -> None:
        # assign incremental IDs if missing
        for idx, exp in enumerate(expenses, start=1):
            if exp.id is None:
                exp.id = idx
        with open(self.filepath, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(CSV_HEADER)
            for exp in expenses:
                writer.writerow(exp.to_row())

    def append_expense(self, expense: Expense) -> None:
        # read existing to determine next ID
        expenses = self.load_expenses()
        max_id = max((e.id or 0) for e in expenses) if expenses else 0
        expense.id = max_id + 1
        with open(self.filepath, "a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(expense.to_row())

    def backup(self, backup_dir: str = "src/data/backups") -> str:
        Path(backup_dir).mkdir(parents=True, exist_ok=True)
        backup_name = f"expenses_backup_{self.filepath.stem}_{int(Path().stat().st_ctime) if hasattr(Path(), 'stat') else ''}.csv"
        backup_path = Path(backup_dir) / backup_name
        shutil.copy(self.filepath, backup_path)
        return str(backup_path)

    def restore(self, backup_path: str) -> None:
        if not Path(backup_path).exists():
            raise FileNotFoundError("Backup file not found.")
        shutil.copy(backup_path, self.filepath)
