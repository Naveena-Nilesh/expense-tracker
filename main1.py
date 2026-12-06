#**evel 1  Basic application**

#Must build

#This is your first working version.

#- Add an expense.
#- View all expenses.
#- Delete an expense.
#- Categorise expenses.
#- Calculate total expenditure.
#- Validate user input.

expenses = []
categories = ["Food", "Travel", "Bills", "Shopping", "Other"]

def add_expense():
    try:
        amount = float(input("Amount: "))
        if amount <= 0:
            print("Amount must be more than 0.")
            return
    except ValueError:
        print("Please type a number.")
        return

    print("Categories:")
    for i, c in enumerate(categories, start=1):
        print(i, c)
    try:
        category = categories[int(input("Pick a number: ")) - 1]
    except (ValueError, IndexError):
        print("Invalid category.")
        return

    date = input("Date (YYYY-MM-DD): ")
    expenses.append({"amount": amount, "category": category, "date": date})
    print("Expense added!")