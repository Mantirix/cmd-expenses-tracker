"""Contains the definition of the Expense class."""

from datetime import datetime


class Expense:
    """Holds the data for one expense."""

    DATE_FORMAT = "%Y-%m-%d"


    def __init__(self, expense_date: str = "", category: str = "",
                 amount: float = 0.0, description: str = "",
                 expense_id: int = 0) -> None:
        """Store the expense's data."""
        self.id = expense_id
        self.expense_date = expense_date
        self.category = category
        self.amount = amount
        self.description = description


    def is_valid(self) -> bool:
        """Return True if the expense has a real date, category and amount."""
        try:
            datetime.strptime(self.expense_date, self.DATE_FORMAT)
        except ValueError:
            return False
        return len(self.category) > 0 and self.amount > 0


    def to_dict(self) -> dict:
        """Return the expense as a dictionary, ready to save as JSON."""
        return {
            "id": self.id,
            "date": self.expense_date,
            "category": self.category,
            "amount": self.amount,
            "description": self.description,
        }


    @classmethod
    def from_dict(cls, data: dict) -> "Expense":
        """Create an Expense from a dictionary read from a JSON file."""
        return cls(expense_date=data["date"],
                   category=data["category"],
                   amount=float(data["amount"]),
                   description=data.get("description", ""),
                   expense_id=data.get("id", 0))


    def __str__(self) -> str:
        """Return the expense as readable text."""
        return (f"{self.expense_date}  {self.category:<15} "
                f"${self.amount:>8.2f}  {self.description}")