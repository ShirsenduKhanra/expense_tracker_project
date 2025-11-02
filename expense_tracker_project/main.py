from modules.expense import Expense
from modules.file_operations import save_expense, load_expenses
from modules.category_summarizer import summarize_by_category

def display_menu():
    print("\n--- Expense Tracker ---")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Summarize by Category")
    print("4. Exit")

def add_expense():
    try:
        amount = input("Enter amount: ")
        category = input("Enter category: ")
        date = input("Enter date (YYYY-MM-DD): ")

        expense = Expense(amount, category, date)
        save_expense(expense)
        print("✅ Expense added successfully!")
    except ValueError as e:
        print(f"❌ Error: {e}")

def view_expenses():
    expenses = load_expenses()
    if not expenses:
        print("No expenses recorded yet.")
        return
    print("\n--- All Expenses ---")
    print(f"{'Amount':<10}{'Category':<15}{'Date'}")
    print("-" * 40)
    for exp in expenses:
        print(f"{exp.amount:<10.2f}{exp.category:<15}{exp.date}")

def summarize_expenses():
    expenses = load_expenses()
    if not expenses:
        print("No expenses to summarize.")
        return
    summary = summarize_by_category(expenses)
    print("\n--- Expense Summary by Category ---")
    print(f"{'Category':<15}{'Total Amount'}")
    print("-" * 30)
    for category, total in summary.items():
        print(f"{category:<15}{total:.2f}")

def main():
    while True:
        display_menu()
        choice = input("Enter your choice: ")
        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            summarize_expenses()
        elif choice == "4":
            print("Exiting Expense Tracker. Goodbye!")
            break
        else:
            print("❌ Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
