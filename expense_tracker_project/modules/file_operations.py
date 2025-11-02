import os
from .expense import Expense

# Get absolute path to the expenses.txt file
DATA_FILE = os.path.join(os.path.dirname(__file__), "..", "data", "expenses.txt")
DATA_FILE = os.path.abspath(DATA_FILE)

def save_expense(expense):
    """Save a single expense record to the file."""
    with open(DATA_FILE, "a") as file:
        file.write(str(expense) + "\n")


def load_expenses():
    """Load all expenses from the file."""
    if not os.path.exists(DATA_FILE):
        return []

    expenses = []
    with open(DATA_FILE, "r") as file:
        for line in file:
            line = line.strip()
            if line:  # skip empty lines
                amount, category, date = line.split(",")
                expenses.append(Expense(amount, category, date))
    return expenses
