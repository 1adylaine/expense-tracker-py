import os
from expense import add_transaction, total_balance, type_balance, TransactionType, Account, get_int

transactions = []

# Cross-platform screen clear (works on Windows and Linux/Mac)
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def default_display():
    print("-----BALANCE-----")
    balance = total_balance(transactions)
    print(f"${balance}")

    print("-----INCOME-----")
    income = type_balance(TransactionType.INCOME, transactions)
    print(f"${income}")

    print("-----EXPENSE-----")
    expense = type_balance(TransactionType.EXPENSE, transactions)
    print(f"${expense}")

    print("\n====ADD TRANSACTION====")

while True:
    default_display()

    choice = get_int("\n[1] Add Transaction [2] Exit: ")

    if choice == 1:
        clear_screen()
        trans = add_transaction()
        if trans:
            transactions.append(trans)
    elif choice == 2:
        print("Exiting...")
        break
    else:
        print("Invalid input!")