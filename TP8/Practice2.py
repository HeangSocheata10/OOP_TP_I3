from abc import ABC, abstractmethod


class BankAccount(ABC):

    def __init__(self, balance):
        self.balance = balance

    @abstractmethod
    def deposit(self, amount):
        pass

    @abstractmethod
    def withdraw(self, amount):
        pass

    def check_balance(self):
        print("Balance: $", self.balance)


class SavingAccount(BankAccount):

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print("Deposited: $", amount)
        else:
            print("Invalid deposit!")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid amount!")
        elif amount > self.balance:
            print("Insufficient balance!")
        else:
            self.balance -= amount
            print("Withdrawn: $", amount)


class CurrentAccount(BankAccount):

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print("Deposited: $", amount)
        else:
            print("Invalid deposit!")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid amount!")
        elif amount > self.balance:
            print("Insufficient balance!")
        else:
            self.balance -= amount
            print("Withdrawn: $", amount)


# Create objects
saving = SavingAccount(500)
current = CurrentAccount(1000)

print("Saving Account")
saving.deposit(200)
saving.withdraw(100)
saving.check_balance()

print("\nCurrent Account")
current.deposit(300)
current.withdraw(200)
current.check_balance()
        
        