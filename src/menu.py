# src/menu.py
import os
from typing import List
from src.file_manager import FileManager
from src.expense import Expense
from src.utils import validate_amount, validate_date, total_and_average
from src.reports import category_summary, monthly_report, search_expenses

class Menu:
    def __init__(self, data_path: str = "src/data/expenses.csv"):
        self.fm = FileManager(data_path)
        self.expenses: List[Expense] = self.fm.load_expenses()

    def clear(self):
        os.system("cls" if os.name == "nt" else "clear")

    def pause(self):
        input("\nPress Enter to continue...")

    def show_main(self):
        while True:
            self.clear()
            print("="*42)
            print("     PERSONAL FINANCE MANAGER")
            print("="*42)
            print("\nMAIN MENU:")
            print("1. Add New Expense")
            print("2. View All Expenses")
            print("3. View Category-wise Summary")
            print("4. Generate Monthly Report")
            print("5. Search Expenses")
            print("6. Backup Data")
            print("7. Restore Data from Backup")
            print("8. Exit")
            choice = input("\nEnter your choice (1-8): ").strip()
            if choice == "1":
                self.add_expense()
            elif choice == "2":
                self.view_all()
            elif choice == "3":
                self.view_category_summary()
            elif choice == "4":
                self.generate_monthly_report()
            elif choice == "5":
                self.search()
            elif choice == "6":
                self.backup()
            elif choice == "7":
                self.restore()
            elif choice == "8":
                print("Goodbye!")
                break
            else:
                print("Invalid choice. Try again.")
                self.pause()

    def add_expense(self):
        self.clear()
        print("ADD NEW EXPENSE:")
        try:
            amount = validate_amount(input("Enter amount: ").strip())
            category = input("Enter category (Food/Transport/Entertainment/Shopping/Other): ").strip() or "Other"
            date = validate_date(input("Enter date (YYYY-MM-DD): ").strip())
            description = input("Enter description: ").strip()
            exp = Expense(amount=amount, category=category, date=date, description=description)
            self.fm.append_expense(exp)
            # reload local list
            self.expenses = self.fm.load_expenses()
            print("\n✅ Expense added successfully!")
        except Exception as e:
            print(f"\nError: {e}")
        self.pause()

    def view_all(self):
        self.clear()
        print("ALL EXPENSES:")
        expenses = self.fm.load_expenses()
        if not expenses:
            print("No expenses found.")
        else:
            for e in expenses:
                print(f"{e.id:3} | {e}")
        self.pause()

    def view_category_summary(self):
        self.clear()
        expenses = self.fm.load_expenses()
        summary = category_summary(expenses)
        if not summary:
            print("No expenses to summarize.")
        else:
            print("Category-wise summary:")
            for cat, amt in summary.items():
                print(f"{cat:15} - ₹{amt:.2f}")
            totals = total_and_average(expenses)
            print("\nTotal: ₹{:.2f} | Average: ₹{:.2f}".format(totals["total"], totals["average"]))
        self.pause()

    def generate_monthly_report(self):
        self.clear()
        try:
            y = int(input("Enter year (YYYY): ").strip())
            m = int(input("Enter month (1-12): ").strip())
            rep = monthly_report(self.fm.load_expenses(), y, m)
            print(f"\nMonthly report for {y}-{m:02}:")
            print(f"Count: {rep['count']} | Total: ₹{rep['total']:.2f} | Average: ₹{rep['average']:.2f}")
            print("By category:")
            for k, v in rep["by_category"].items():
                print(f"  {k:12} : ₹{v:.2f}")
        except Exception as e:
            print(f"Error: {e}")
        self.pause()

    def search(self):
        self.clear()
        kw = input("Enter search keyword (category/description/date): ").strip()
        results = search_expenses(self.fm.load_expenses(), kw)
        if not results:
            print("No matching expenses.")
        else:
            for e in results:
                print(f"{e.id:3} | {e}")
        self.pause()

    def backup(self):
        self.clear()
        path = self.fm.backup()
        print(f"Backup created at: {path}")
        self.pause()

    def restore(self):
        self.clear()
        path = input("Enter backup file path to restore: ").strip()
        try:
            self.fm.restore(path)
            self.expenses = self.fm.load_expenses()
            print("Restore completed.")
        except Exception as e:
            print(f"Restore failed: {e}")
        self.pause()
