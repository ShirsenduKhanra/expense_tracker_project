import re
from datetime import datetime

class Expense:
    def __init__(self, amount, category, date):
        if not self._validate_amount(amount):
            raise ValueError("Invalid amount. Must be numeric and positive.")
        if not self._validate_date(date):
            raise ValueError("Invalid date format. Use YYYY-MM-DD.")

        self.amount = float(amount)
        self.category = category.strip().title()
        self.date = date

    def __str__(self):
        return f"{self.amount:.2f},{self.category},{self.date}"

    @staticmethod
    def _validate_amount(amount):
        try:
            return float(amount) > 0
        except ValueError:
            return False

    @staticmethod
    def _validate_date(date_str):
        pattern = r"^\d{4}-\d{2}-\d{2}$"
        if not re.match(pattern, date_str):
            return False
        try:
            datetime.strptime(date_str, "%Y-%m-%d")
            return True
        except ValueError:
            return False
