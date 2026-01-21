import json
import os

# Define the Account class
class Account:
    def __init__(self, account_number, pin, balance=0):
        self.account_number = account_number
        self.pin = pin
        self.balance = balance
        self.transaction_history = []

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            self.transaction_history.append(f"Deposited: ${amount}")
            return True
        return False

    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            self.transaction_history.append(f"Withdrew: ${amount}")
            return True
        return False

    def get_balance(self):
        return self.balance

    def get_transaction_history(self):
        return self.transaction_history

# Define the Bank class
class Bank:
    def __init__(self):
        self.accounts = {}
        self.load_data()

    def add_account(self, account):
        self.accounts[account.account_number] = account

    def get_account(self, account_number):
        return self.accounts.get(account_number)

    def delete_account(self, account_number):
        if account_number in self.accounts:
            del self.accounts[account_number]
            return True
        return False

    def view_all_accounts(self):
        return self.accounts

    def save_data(self):
        data = {}
        for acc_num, account in self.accounts.items():
            data[acc_num] = {
                "pin": account.pin,
                "balance": account.balance,
                "transaction_history": account.transaction_history
            }
        with open("bank_data.json", "w") as file:
            json.dump(data, file)

    def load_data(self):
        if os.path.exists("bank_data.json"):
            with open("bank_data.json", "r") as file:
                data = json.load(file)
                for acc_num, acc_data in data.items():
                    account = Account(acc_num, acc_data["pin"], acc_data["balance"])
                    account.transaction_history = acc_data["transaction_history"]
                    self.accounts[acc_num] = account

# Define the ATM class for user interaction
class ATM:
    def __init__(self, bank):
        self.bank = bank

    def main_menu(self):
        while True:
            print("\nWelcome to the Banking System")
            print("1. Open New Account")
            print("2. Access Existing Account")
            print("3. Admin Menu")
            print("4. Exit")
            choice = input("Enter your choice: ")

            if choice == "1":
                self.open_new_account()
            elif choice == "2":
                self.access_existing_account()
            elif choice == "3":
                self.admin_menu()
            elif choice == "4":
                self.bank.save_data()
                print("Exiting the system. Goodbye!")
                break
            else:
                print("Invalid choice. Please try again.")

    def open_new_account(self):
        account_number = input("Enter a unique account number: ")
        if self.bank.get_account(account_number):
            print("Account number already exists. Please try again.")
            return

        pin = input("Set a 4-digit PIN: ")
        if len(pin) != 4 or not pin.isdigit():
            print("Invalid PIN. It must be a 4-digit number.")
            return

        balance = float(input("Enter initial balance: "))
        if balance < 0:
            print("Invalid balance. It must be a positive number.")
            return

        new_account = Account(account_number, pin, balance)
        self.bank.add_account(new_account)
        print("Account created successfully!")

    def access_existing_account(self):
        account_number = input("Enter your account number: ")
        account = self.bank.get_account(account_number)
        if not account:
            print("Account not found.")
            return

        pin = input("Enter your 4-digit PIN: ")
        if pin != account.pin:
            print("Incorrect PIN.")
            return

        while True:
            print("\nAccount Menu")
            print("1. Check Balance")
            print("2. Deposit Money")
            print("3. Withdraw Money")
            print("4. View Transaction History")
            print("5. Return to Main Menu")
            choice = input("Enter your choice: ")

            if choice == "1":
                print(f"Your current balance is: ${account.get_balance()}")
            elif choice == "2":
                amount = float(input("Enter amount to deposit: "))
                if account.deposit(amount):
                    print("Deposit successful.")
                else:
                    print("Invalid deposit amount.")
            elif choice == "3":
                amount = float(input("Enter amount to withdraw: "))
                if account.withdraw(amount):
                    print("Withdrawal successful.")
                else:
                    print("Insufficient balance or invalid amount.")
            elif choice == "4":
                print("Transaction History:")
                for transaction in account.get_transaction_history():
                    print(transaction)
            elif choice == "5":
                break
            else:
                print("Invalid choice. Please try again.")

    def admin_menu(self):
        while True:
            print("\nAdmin Menu")
            print("1. View All Accounts")
            print("2. Delete Account")
            print("3. Return to Main Menu")
            choice = input("Enter your choice: ")

            if choice == "1":
                accounts = self.bank.view_all_accounts()
                for acc_num, account in accounts.items():
                    print(f"Account Number: {acc_num}, Balance: ${account.get_balance()}")
            elif choice == "2":
                account_number = input("Enter account number to delete: ")
                if self.bank.delete_account(account_number):
                    print("Account deleted successfully.")
                else:
                    print("Account not found.")
            elif choice == "3":
                break
            else:
                print("Invalid choice. Please try again.")

# Main program
if __name__ == "__main__":
    bank = Bank()
    atm = ATM(bank)
    atm.main_menu() 