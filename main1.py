#**evel 1  Basic application**

#Must build

#This is your first working version.

#- Add an expense.
#- View all expenses.
#- Delete an expense.
#- Categorise expenses.
#- Calculate total expenditure.
#- Validate user input.

expenses = []#storage for expenses

def add_expense():
    amount = float(input("Enter the amount of the expense: "))
    if not amount.is_numeric():
        print("Invalid input. Please enter a valid number.")
        return
    category = input("Category (Food/Travel/Bills/Other): ")
    date = input("Date (YYYY-MM-DD): ")
    expense = {"amount": int(amount), "category": category, "date": date}#builds one expense as dictionary
    expenses.append(expense)
    print("Expense added!")

def view_expenses():
    if len(expenses) == 0:# counts the number of items in the list, if it is 0, there is no item in the list
        print("No expenses yet.")
    for i in range(len(expenses)):
        e = expenses[i]#picks the expense at index i
    print(i + 1, e["date"], e["category"], e["amount"])#i+1 shows 1, 2, 3 instead of 

def delete_expense():
    view_expenses()
    number = input("Which number to delete? ")
    if number.isdigit() and 1 <= int(number) <= len(expenses):
        expenses.pop(int(number) - 1)#-1 convrts 1,2,3 back to 0,1,2 
        print("Deleted!")
    else:
        print("Invalid number.")

def total_expenditure():
    total = 0
    for e in expenses:
        total = total + e["amount"]
    print("Total spent:", total)

while True:
    print("\n1. Add  2. View  3. Delete  4. Total  5. Exit")
    choice = input("Choose: ")
    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        delete_expense()
    elif choice == "4":
        total_expenditure()
    elif choice == "5":
        break
    else:
        print("Invalid choice.")
