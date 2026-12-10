-- Adds sample categories and expenses for testing.
USE expense_tracker;

INSERT INTO categories (name) VALUES
    ('Food'), ('Transportation'), ('Housing'), ('Entertainment'), ('Other');

INSERT INTO expenses (expense_date, category_id, amount, description) VALUES
    ('2026-12-01', 1, 12.50, 'Lunch'),
    ('2026-12-02', 2, 2.90, 'Bus fare'),
    ('2026-12-03', 4, 15.00, 'Movie ticket');