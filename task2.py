import csv
import os
FILE_NAME = "expenses.csv"
CURRENCY  = "₹"
def initialize_file():
    """Create expenses.csv with a header row if it doesn't exist yet."""
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Description", "Amount", "Category", "Date"])
        print(f"[INFO] '{FILE_NAME}' created successfully.\n")
def add_expense(description, amount, category="General", date="N/A"):
    """
    Append one expense record to the CSV file.

    Parameters
    ----------
    description : str   – What the money was spent on
    amount      : float – How much was spent
    category    : str   – Optional category label  (default: "General")
    date        : str   – Optional date string      (default: "N/A")
    """
    try:
        amount = float(amount)          # validate numeric value
        if amount <= 0:
            print("[ERROR] Amount must be a positive number.")
            return
        with open(FILE_NAME, "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([description.strip(), f"{amount:.2f}", category.strip(), date.strip()])
        print(f"[✔] Expense added → {description.strip()}  {CURRENCY}{amount:.2f}  [{category}]\n")
    except ValueError:
        print("[ERROR] Invalid amount. Please enter a number (e.g. 250 or 99.50).\n")
def view_expenses():
    """Read and print all expenses stored in the CSV file."""
    try:
        with open(FILE_NAME, "r") as f:
            reader    = csv.reader(f)
            header    = next(reader, None)   # skip the header row
            rows      = list(reader)
        if not rows:
            print("[INFO] No expenses recorded yet.\n")
            return
        print("\n" + "=" * 58)
        print(f"{'#':<4} {'Description':<22} {'Amount':>10}  {'Category':<12}  {'Date'}")
        print("=" * 58)
        for idx, row in enumerate(rows, start=1):
            desc     = row[0] if len(row) > 0 else "—"
            amount   = row[1] if len(row) > 1 else "0.00"
            category = row[2] if len(row) > 2 else "—"
            date     = row[3] if len(row) > 3 else "—"
            print(f"{idx:<4} {desc:<22} {CURRENCY}{float(amount):>9.2f}  {category:<12}  {date}")
        print("=" * 58 + "\n")
    except FileNotFoundError:
        print(f"[ERROR] '{FILE_NAME}' not found. Add an expense first.\n")
def total_expenses():
    """Calculate and display the sum of all recorded expenses."""
    try:
        total = 0.0
        with open(FILE_NAME, "r") as f:
            reader = csv.reader(f)
            next(reader, None)           # skip header
            for row in reader:
                if len(row) > 1:
                    try:
                        total += float(row[1])
                    except ValueError:
                        pass             # skip rows with bad data
        print(f"{'─' * 40}")
        print(f"  Total Expenses  :  {CURRENCY}{total:.2f}")
        print(f"{'─' * 40}\n")
    except FileNotFoundError:
        print(f"[ERROR] '{FILE_NAME}' not found. Add an expense first.\n")
def view_by_category(target_category):
    """Display only the expenses that belong to a specific category."""
    try:
        found = []
        with open(FILE_NAME, "r") as f:
            reader = csv.reader(f)
            next(reader, None)
            for row in reader:
                if len(row) > 2 and row[2].strip().lower() == target_category.strip().lower():
                    found.append(row)
        if not found:
            print(f"[INFO] No expenses found under category '{target_category}'.\n")
            return
        print(f"\n── Category : {target_category} ──────────────────────")
        subtotal = 0.0
        for idx, row in enumerate(found, start=1):
            amt = float(row[1])
            subtotal += amt
            print(f"  {idx}. {row[0]:<22}  {CURRENCY}{amt:.2f}   {row[3]}")
        print(f"  {'Sub-total':<22}  {CURRENCY}{subtotal:.2f}")
        print()
    except FileNotFoundError:
        print(f"[ERROR] '{FILE_NAME}' not found.\n")
def delete_expense(record_number):
    try:
        with open(FILE_NAME, "r") as f:
            reader = csv.reader(f)
            header = next(reader, [])
            rows   = list(reader)
        if record_number < 1 or record_number > len(rows):
            print(f"[ERROR] Record #{record_number} does not exist.\n")
            return
        removed = rows.pop(record_number - 1)
        with open(FILE_NAME, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(header)
            writer.writerows(rows)
        print(f"[✔] Deleted → {removed[0]}  {CURRENCY}{float(removed[1]):.2f}\n")
    except FileNotFoundError:
        print(f"[ERROR] '{FILE_NAME}' not found.\n")
    except ValueError:
        print("[ERROR] Record number must be an integer.\n")
def show_menu():
    print("╔══════════════════════════════════════╗")
    print("║       💰  EXPENSE  TRACKER  💰       ║")
    print("╠══════════════════════════════════════╣")
    print("║  1. Add Expense                      ║")
    print("║  2. View All Expenses                ║")
    print("║  3. View Total Spent                 ║")
    print("║  4. View Expenses by Category        ║")
    print("║  5. Delete an Expense                ║")
    print("║  6. Exit                             ║")
    print("╚══════════════════════════════════════╝")
def main():
    initialize_file()
while True:
        show_menu()
        choice = input("Enter your choice (1-6): ").strip()
        if choice == "1":
            desc     = input("  Description  : ").strip()
            if not desc:
                print("[ERROR] Description cannot be empty.\n")
                continue
            amount   = input("  Amount (₹)   : ").strip()
            category = input("  Category     : ").strip() or "General"
            date     = input("  Date (DD-MM-YYYY or leave blank): ").strip() or "N/A"
            add_expense(desc, amount, category, date)
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            total_expenses()
        elif choice == "4":
            cat = input("  Enter category name: ").strip()
            if cat:
                view_by_category(cat)
            else:
                print("[ERROR] Category name cannot be empty.\n")
        elif choice == "5":
            view_expenses()
            try:
                num = int(input("  Enter record number to delete: ").strip())
                delete_expense(num)
            except ValueError:
                print("[ERROR] Please enter a valid record number.\n")
        elif choice == "6":
            print("\n[Goodbye] Thanks for using Expense Tracker. Stay financially aware! 👋\n")
            break

        else:
            print("[ERROR] Invalid choice. Please enter a number between 1 and 6.\n")
if __name__ == "__main__":
    main()                                                                                                                                                                                                                                                                                                                                                                                                     