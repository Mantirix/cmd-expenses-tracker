"""Contains the definition of the ExpenseTracker class."""

from typing import List

from application.expense import Expense
from persistence.file_persistence_wrapper import FilePersistenceWrapper
from persistence.mysql_persistence_wrapper import MySQLPersistenceWrapper


class ExpenseTracker:
    """Decides where expenses are saved and works with them."""

    FILE = "file"
    DATABASE = "database"
    BOTH = "both"


    def __init__(self, config: dict) -> None:
        """Store the settings. Saving starts out set to the file."""
        self._config = config
        self._file_wrapper = FilePersistenceWrapper(
            config["file"]["expense_file"])
        self._mysql_wrapper = None
        self._storage = self.FILE


    def set_storage(self, storage: str) -> None:
        """Choose where to save: FILE, DATABASE or BOTH."""
        if storage not in (self.FILE, self.DATABASE, self.BOTH):
            raise ValueError(f"Unknown storage choice: {storage}")
        if storage != self.FILE and self._mysql_wrapper is None:
            self._mysql_wrapper = MySQLPersistenceWrapper(self._config)
        self._storage = storage


    def get_storage(self) -> str:
        """Return the current storage choice."""
        return self._storage


    def add_expense(self, expense: Expense) -> None:
        """Check the expense, then save it to the chosen place(s)."""
        if not expense.is_valid():
            raise ValueError("Expense needs a YYYY-MM-DD date, "
                             "a category and an amount above 0.")
        if self._storage in (self.FILE, self.BOTH):
            self._file_wrapper.save_expense(expense)
        if self._storage in (self.DATABASE, self.BOTH):
            self._mysql_wrapper.save_expense(expense)


    def get_all_expenses(self) -> List[Expense]:
        """Return all expenses. With BOTH, they are read from the database."""
        if self._storage == self.FILE:
            return self._file_wrapper.get_all_expenses()
        return self._mysql_wrapper.get_all_expenses()


    def get_total(self, expenses: List[Expense]) -> float:
        """Return the total amount of the given expenses."""
        return sum(expense.amount for expense in expenses)


    def filter_by_category(self, expenses: List[Expense],
                           category: str) -> List[Expense]:
        """Return only the expenses in the given category."""
        return [expense for expense in expenses
                if expense.category.lower() == category.lower()]