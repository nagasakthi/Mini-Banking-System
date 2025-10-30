import json
import os

DATA_FILE = "accounts.json"

# ---------- Utility Functions ----------
def load_accounts():
    """Load account data from a JSON file."""
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    else:
        # Default demo data
        return {
            "1234": {"pin": "2345", "balance": 1000.00, "history": []},
            "4567": {"pin": "5678", "balance": 4000.00, "history": []},
            "7890": {"pin": "8901", "balance": 5000.00, "history": []},
        }

def save_accounts(accounts):
    """Save account data to a JSON file."""
    with open(DATA_FILE, "w") as file:
        json.dump(accounts, file, indent=4)

# ---------- Core Banking Functions ----------
def check_balance(account):
    print(f"Your current balance is: ₹{account['balance']:.2f}")

def deposit(account):
    try:
        amount = float(input("Enter amount to deposit: ₹"))
        if amount > 0:
            account["balance"] += amount
            account["history"].append(f"Deposited ₹{amount}")
            print(f"Deposit successful! New balance: ₹{account['balance']:.2f}")
        else:
            print("Deposit amount must be positive.")
    except ValueError:
        print("Invalid input. Please enter a number.")

def withdraw(account):
    try:
        amount = float(input("Enter amount to withdraw: ₹"))
        if amount > 0:
            if account["balance"] >= amount:
                account["balance"] -= amount
                account["history"].append(f"Withdrew ₹{amount}")
                print(f"Withdrawal successful! New balance: ₹{account['balance']:.2f}")
            else:
                print("Insufficient funds.")
        else:
            print("Withdrawal amount must be positive.")
    except ValueError:
        print("Invalid input. Please enter a number.")

def show_history(account):
    print("\nTransaction History:")
    if account["history"]:
        for entry in account["history"]:
            print(" -", entry)
    else:
        print("No transactions yet.")

# ---------- Main Program ----------
def main():
    accounts = load_accounts()

    print("Welcome to the Python Mini Banking System")
    acc_no = input("Enter your account number: ")
    pin = input("Enter your PIN: ")

    if acc_no in accounts and accounts[acc_no]["pin"] == pin:
        print(f"\nLogin successful! Welcome, Account {acc_no}")
        account = accounts[acc_no]

        while True:
            print("\n ATM Menu:")
            print("1. Check Balance")
            print("2. Deposit")
            print("3. Withdraw")
            print("4. Transaction History")
            print("5. Exit")

            choice = input("Enter your choice (1-5): ")

            if choice == "1":
                check_balance(account)
            elif choice == "2":
                deposit(account)
            elif choice == "3":
                withdraw(account)
            elif choice == "4":
                show_history(account)
            elif choice == "5":
                print("Saving your data... Goodbye!")
                save_accounts(accounts)
                break
            else:
                print("Invalid choice, please try again.")
    else:
        print("Invalid account number or PIN.")

if __name__ == "__main__":
    main()
