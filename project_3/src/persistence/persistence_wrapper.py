"""Contains the definition of the PersistenceWrapper base class."""

from abc import ABC, abstractmethod
from typing import List

from application.expense import Expense


class PersistenceWrapper(ABC):
    """Lists the methods every way of saving expenses must have."""

    @abstractmethod
    def save_expense(self, expense: Expense) -> None:
        """Save one expense."""
        pass


    @abstractmethod
    def get_all_expenses(self) -> List[Expense]:
        """Return every saved expense."""
        pass