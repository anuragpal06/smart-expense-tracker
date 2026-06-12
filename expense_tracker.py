import csv

FILENAME = "expenses.csv"


def add_expense():
    category = input("Enter category (Food/Travel/Shopping/etc): ")
    amount = float(input("Enter amount: "))
    description = input("Enter description: ")

    with open(FILENAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([category, amount, description])

    print("✅ Expense added successfully!")


def view_expenses():
    try:
        with open(FILENAME, "r") as file:
            reader = csv.reader(file)

            print("\n--- All Expenses ---")
            for row in reader:
                print(
                    f"Category: {row[0]} | Amount: ₹{row[1]} | Description: {row[2]}"
                )

    except FileNotFoundError:
        print("⚠️ No expenses found.")


def total_expense():
    total = 0

    try:
        with open(FILENAME, "r") as file:
            reader = csv.reader(file)

            for row in reader:
                total += float(row[1])

        print(f"\n💰 Total Expense: ₹{total}")

    except FileNotFoundError:
        print("⚠️ No expenses found.")


while True:
    print("\n===== Smart Expense Tracker =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Show Total Expense")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        total_expense()

    elif choice == "4":
        print("👋 Exiting Expense Tracker...")
        break

    else:
        print("❌ Invalid choice. Try again.")