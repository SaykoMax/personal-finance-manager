# tests/test_file_manager.py
import tempfile
from src.file_manager import FileManager
from src.expense import Expense
import os

def test_save_and_load():
    tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".csv")
    tmp.close()
    fm = FileManager(tmp.name)
    exp = Expense(amount=10, category="Test", date="2024-01-01", description="x")
    fm.append_expense(exp)
    loaded = fm.load_expenses()
    assert any(e.amount == 10 for e in loaded)
    os.remove(tmp.name)
