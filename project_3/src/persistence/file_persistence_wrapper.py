"""Contains the definition of the FilePersistenceWrapper class."""

import json
import os
from typing import List

from application.expense import Expense
from persistence.persistence_wrapper import PersistenceWrapper


class FilePersistenceWrapper(PersistenceWrapper):
    """Saves expenses to a JSON file."""

    def __init__(self, filename: str) -> None:
        """Remember which file to use."""
        self._filename = filename


    def save_expense(self, expense: Expense) -> None:
        """Add one expense to the end of the file."""
        expenses = self._read_file()
        expenses.append(expense.to_dict())
        with open(self._filename, "w") as f:
            json.dump(expenses, f, indent=4)


    def get_all_expenses(self) -> List[Expense]:
        """Return every expense saved in the file."""
        return [Expense.from_dict(item) for item in self._read_file()]


    def _read_file(self) -> list:
        """Return the file's contents as a list, or an empty list."""
        if not os.path.exists(self._filename):
            return []
        with open(self._filename, "r") as f:
            return json.load(f)