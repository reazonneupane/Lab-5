class BankAccount:
    def __init__(self, account_holder, account_number, balance=0):
        self.account_holder = account_holder
        self.account_number = account_number
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited {amount}. New balance = {self.balance}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            print(f"Withdrew {amount}. New balance = {self.balance}")
        else:
            print("Invalid withdrawal amount or insufficient balance.")

    def show_balance(self):
        print(f"Account Holder: {self.account_holder}, Balance: {self.balance}")


acc1 = BankAccount("Reazon Neupane", "1001", 1000)
acc1.show_balance()

acc1.deposit(500)
acc1.withdraw(300)
acc1.show_balance()
