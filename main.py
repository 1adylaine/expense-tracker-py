import os
from expense import add_transaction, total_balance, type_balance, TransactionType, Account, get_int, account_balance, transaction_history, remove_transaction
from file_handler import save_transactions, load_transactions

transactions = []

load_transactions(transactions)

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

def accounts_balance_display():
    #Display total balance in each account type (cash, gcash, or card) //does this belong here or in expense
    print("----ACCOUNTS BALANCE----")
    cash = account_balance(Account.CASH, transactions)
    gcash = account_balance(Account.GCASH, transactions)
    card = account_balance(Account.CARD, transactions)
    
    print(f"CASH: ${cash}")
    print(f"GCASH: ${gcash}")
    print(f"CARD: ${card}")

while True:
    clear_screen()
    default_display()

    choice = get_int("\n[1] Add Transaction  \n[2] Show Account Balance  \n[3] Show Transaction History \n[4] Remove Transaction \n[5] Exit \nEnter choice: ")

    if choice == 1:
        clear_screen()
        trans = add_transaction()
        if trans:
            transactions.append(trans)
    elif choice == 2:
        clear_screen()
        accounts_balance_display()
        input("\nPress Enter to continue...")  
    elif choice == 3:
        clear_screen()
        transaction_history(transactions)
        input("\nPress Enter to continue...")  
    elif choice == 4:
        clear_screen()
        transaction_history(transactions)
        remove_transaction(transactions)
        input("\nPress Enter to continue...")  
    elif choice == 5:
        save_transactions(transactions)
        print("Exiting...")
        break
    else:
        print("Invalid input!")

    