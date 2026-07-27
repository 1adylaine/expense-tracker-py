import json
import os
from expense import Transaction, TransactionType, Account
from datetime import datetime

FILENAME =  "transactions.json"

def save_transactions(transactions):
    #Save data to tis JSON file.
    data = []
    for trans in transactions:
        data.append({
            "name": trans.name,
            "amount": trans.amount,
            "type": trans.type.value,
            "account": trans.account.value,
            "date": trans.date.isoformat()
        })

    with open(FILENAME, "w") as f:
        json.dump(data, f, indent=2)
    print(f"Transactions saved to {FILENAME}")  

def load_transactions(transactions):
    #load data from JSON file.
    if not os.path.exists(FILENAME):
        print(f"No save file found. Starting fresh.")
        return  

    try:
        with open(FILENAME, "r") as f:
            data = json.load(f)
        for item in data:
            trans = Transaction(
                name=item["name"],
                amount=item["amount"],
                type=TransactionType(item["type"]),
                account=Account(item["account"]),
                date=datetime.fromisoformat(item["date"])
            )
            transactions.append(trans)

        print(f"Loaded {len(transactions)} transactions")
    except Exception as e:
        print(f"Error loading transactions: {e}")