from dataclasses import dataclass
from enum import Enum
from datetime import datetime

class TransactionType(Enum):
    INCOME = "income"
    EXPENSE = "expense"

class Account(Enum):
    CASH = "cash"
    GCASH = "gcash"
    CARD = "card"

@dataclass
class Transaction:
    #Structure of single financial transaction
    name: str
    amount: float
    type: TransactionType
    account: Account
    date: datetime

def get_int(prompt="Enter choice: "):
    #Get integer input from use with validation.
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input! Please enter a number.\n")
        

def add_transaction():
    #Get transaction information from user input.
    name = input("Enter transaction description: ")

    try:
        amount = float(input("Enter amount: "))
    except ValueError:
        print("Invalid Input!\n")
        return None
    
    print("Select Transaction Type")
    type_choice = get_int("[1] Income  [2] Expense: ")
    type = (TransactionType.INCOME if type_choice == 1 else TransactionType.EXPENSE
    )

    print("Select Account")
    account_choice = get_int("[1] Cash  [2] Gcash  [3] Bank: ")
    #Use map for if statements using num input
    account_map = {
        1: Account.CASH,
        2: Account.GCASH,
        3: Account.CARD
    }

    account = account_map.get(account_choice)
    if not account:
        print("Invalid account choice!")
        return None

    date = datetime.now()
    return Transaction(name, amount, type, account, date)

def type_balance(transaction_type, transactions):
    #Calculate total balance for specific transaction type.
    balance = 0.0
    for transaction in transactions:
        if transaction.type == transaction_type:
            balance += transaction.amount
    return balance

def total_balance(transactions):
    #Calculate total balance (income - expense).
    balance = type_balance(TransactionType.INCOME, transactions) - type_balance(TransactionType.EXPENSE, transactions)
    return balance

def account_balance(account_type, transactions):
    #Calculate total balance for specific transaction type.
    balance = 0.0
    for transaction in transactions:
        if transaction.account == account_type:
            if transaction.type == TransactionType.INCOME:
                balance += transaction.amount
            else:
                balance -= transaction.amount
    return balance

def transaction_history(transactions):
    for transaction in transactions:
        date_str = transaction.date.strftime('%m/%d/%Y')
        trans_type = transaction.type.value  # Get enum value
        account = transaction.account.value
        print(f"{trans_type} || {transaction.amount} || {account} || {transaction.name} || {date_str}")
    #does this belong here or in main?


def remove_transaction(transactions):
    #deletes transaction in the list (specific, lastest, or delete all transaction)
    print("[1] Delete specific transaction \n[2] Delete latest transaction \n[3] Clear transaction")
    choice = get_int("Enter choice: ")

    if choice == 1:
        delete = get_int("Enter Transaction number to delete: ")
        delete -= 1
        del transactions[delete]
        print("---Updated Transactions List---")
        transaction_history(transactions)
    elif choice == 2:
        transactions.pop()
        print("---Updated Transactions List---")
        transaction_history(transactions)
    elif choice == 3:
        confirm = input("Are you sure you want to clear transaction? [Y/N]: ")
        if confirm in ('n', 'N'):
            print("Request cancelled. Returning to menu...")
            return
        else:
            print("Successfully cleared.")
            transactions.clear()
    else:
        print("Invalid input!")

