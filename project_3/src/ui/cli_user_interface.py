"""Contains the definition of the CliUserInterface class."""

import sys

from prettytable import PrettyTable

from application.expense import Expense
from application.expense_tracker import ExpenseTracker


class CliUserInterface:
    """Handles everything the user sees and types."""

    def __init__(self, config: dict) -> None:
        """Store the app name and create the ExpenseTracker."""
        self._app_name = config["meta"]["app_name"]
        self._expense_tracker = ExpenseTracker(config)


    def start(self) -> None:
        """Show the menu over and over until the user exits."""
        while True:
            self.print_menu()
            self.process_menu_choice()


    def print_menu(self) -> None:
        """Print the menu and the current storage choice."""
        print(f"\n\t{self._app_name}")
        print(f"\tSaving to: {self._expense_tracker.get_storage()}\n")
        print("\t1. Choose Where to Save")
        print("\t2. Add Expense")
        print("\t3. List Expenses")
        print("\t4. List Expenses by Category")
        print("\t5. Exit\n")


    def process_menu_choice(self) -> None:
        """Read the user's choice and run the matching method."""
        menu_choice = input("Select Menu Item: ").strip()
        match menu_choice:
            case "1": self.choose_storage()
            case "2": self.add_expense()
            case "3": self.list_expenses()
            case "4": self.list_expenses_by_category()
            case "5": sys.exit(0)
            case _: print("Invalid menu choice. Enter a number from 1 to 5.")


    def choose_storage(self) -> None:
        """Let the user pick file, database or both."""
        print("\t1. File\n\t2. Database\n\t3. Both")
        choice = input("Save to: ").strip()
        match choice:
            case "1": storage = ExpenseTracker.FILE
            case "2": storage = ExpenseTracker.DATABASE
            case "3": storage = ExpenseTracker.BOTH
            case _:
                print("Invalid choice. Nothing changed.")
                return
        try:
            self._expense_tracker.set_storage(storage)
            print(f"Now saving to: {storage}")
        except Exception as e:
            print(f"Could not connect to the database. Is MAMP running? ({e})")


    def add_expense(self) -> None:
        """Ask for an expense's details and save it."""
        try:
            expense = Expense(
                expense_date=input("Date (YYYY-MM-DD): ").strip(),
                category=input("Category: ").strip(),
                amount=float(input("Amount: ").strip()),
                description=input("Description: ").strip())
            self._expense_tracker.add_expense(expense)
            print("Expense saved.")
        except ValueError as e:
            print(f"Expense not saved: {e}")
        except Exception as e:
            print(f"Problem saving expense: {e}")


    def list_expenses(self) -> None:
        """Show every expense in a table."""
        try:
            self.print_expense_table(self._expense_tracker.get_all_expenses())
        except Exception as e:
            print(f"Problem reading expenses: {e}")


    def list_expenses_by_category(self) -> None:
        """Show only the expenses in one category."""
        category = input("Category: ").strip()
        try:
            expenses = self._expense_tracker.get_all_expenses()
            self.print_expense_table(
                self._expense_tracker.filter_by_category(expenses, category))
        except Exception as e:
            print(f"Problem reading expenses: {e}")


    def print_expense_table(self, expenses: list) -> None:
        """Print the expenses in a table with a total underneath."""
        if not expenses:
            print("No expenses found.")
            return
        table = PrettyTable()
        table.field_names = ["Date", "Category", "Amount", "Description"]
        table.align = "l"
        for expense in expenses:
            table.add_row([expense.expense_date, expense.category,
                           f"${expense.amount:.2f}", expense.description])
        print(table)
        total = self._expense_tracker.get_total(expenses)
        print(f"Total: ${total:.2f}")