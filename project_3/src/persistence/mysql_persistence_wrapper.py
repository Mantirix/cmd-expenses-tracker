"""Contains the definition of the MySQLPersistenceWrapper class."""

from typing import List

from mysql.connector.pooling import MySQLConnectionPool

from application.expense import Expense
from persistence.persistence_wrapper import PersistenceWrapper


class MySQLPersistenceWrapper(PersistenceWrapper):
    """Saves expenses to the MySQL database."""

    # SQL queries. %s marks where a value gets filled in safely.
    SELECT_ALL_EXPENSES = (
        "SELECT expenses.id, expense_date, categories.name, amount, "
        "description "
        "FROM expenses JOIN categories "
        "ON expenses.category_id = categories.id "
        "ORDER BY expense_date"
    )
    SELECT_CATEGORY_ID = "SELECT id FROM categories WHERE name = %s"
    INSERT_CATEGORY = "INSERT INTO categories (name) VALUES (%s)"
    INSERT_EXPENSE = (
        "INSERT INTO expenses "
        "(expense_date, category_id, amount, description) "
        "VALUES (%s, %s, %s, %s)"
    )


    def __init__(self, config: dict) -> None:
        """Create a pool of database connections from the settings."""
        db_config = config["db"]
        self._db_pool = MySQLConnectionPool(
            pool_name=db_config["pool"]["pool_name"],
            pool_size=db_config["pool"]["pool_size"],
            pool_reset_session=db_config["pool"]["pool_reset_session"],
            connection_timeout=db_config["pool"]["connection_timeout"],
            autocommit=db_config["pool"]["autocommit"],
            host=db_config["connection"]["host"],
            port=db_config["connection"]["port"],
            database=db_config["connection"]["database"],
            user=db_config["connection"]["user"],
            password=db_config["connection"]["password"]
        )


    def save_expense(self, expense: Expense) -> None:
        """Insert one expense, adding its category first if it is new."""
        with self._db_pool.get_connection() as connection:
            with connection.cursor() as cursor:
                category_id = self._get_or_create_category_id(
                    cursor, expense.category)
                cursor.execute(self.INSERT_EXPENSE,
                               (expense.expense_date, category_id,
                                expense.amount, expense.description))
                expense.id = cursor.lastrowid
            connection.commit()


    def get_all_expenses(self) -> List[Expense]:
        """Return every expense in the database, oldest first."""
        with self._db_pool.get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute(self.SELECT_ALL_EXPENSES)
                rows = cursor.fetchall()

        expenses = []
        for row in rows:
            expenses.append(Expense(expense_id=row[0],
                                    expense_date=str(row[1]),
                                    category=row[2],
                                    amount=float(row[3]),
                                    description=row[4]))
        return expenses


    def _get_or_create_category_id(self, cursor, name: str) -> int:
        """Return the category's id, adding the category if needed."""
        cursor.execute(self.SELECT_CATEGORY_ID, (name,))
        row = cursor.fetchone()
        if row:
            return row[0]
        cursor.execute(self.INSERT_CATEGORY, (name,))
        return cursor.lastrowid