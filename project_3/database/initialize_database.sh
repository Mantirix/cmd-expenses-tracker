#!/bin/bash
# Drops and recreates the expense_tracker database with test data.

# Run from this script's folder, wherever it was started from.
cd "$(dirname "$0")"

# MAMP's default login. Change these if yours are different.
DB_USER="root"
DB_PASSWORD="root"

echo "Dropping database..."
mysql -u "$DB_USER" -p"$DB_PASSWORD" < drop_database.sql

echo "Creating database..."
mysql -u "$DB_USER" -p"$DB_PASSWORD" < create_database.sql

echo "Creating tables..."
mysql -u "$DB_USER" -p"$DB_PASSWORD" < create_tables.sql

echo "Inserting test data..."
mysql -u "$DB_USER" -p"$DB_PASSWORD" < insert_test_data.sql

echo "Done!"