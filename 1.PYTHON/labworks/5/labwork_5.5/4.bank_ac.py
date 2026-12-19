from abc import ABC, abstractmethod


# Abstract Class

class Account(ABC):

    @abstractmethod
    def deposit(self, amount):
        pass

    @abstractmethod
    def withdraw(self, amount):
        pass


# BankAccount Class

class BankAccount(Account):

    def __init__(self, account_number, balance):
        self.__account_number = account_number
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Amount Deposited Successfully")
        else:
            print("Invalid Amount")

    def withdraw(self, amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            print("Amount Withdrawn Successfully")
        else:
            print("Insufficient Balance")

    def get_balance(self):
        return self.__balance

    def set_balance(self, balance):
        self.__balance = balance


# SavingsAccount Class

class SavingsAccount(BankAccount):

    def __init__(self, account_number, balance, interest_rate):
        super().__init__(account_number, balance)
        self.interest_rate = interest_rate

    def add_interest(self):
        interest = self.get_balance() * self.interest_rate / 100

        self.deposit(interest)

        print("Interest Added:", interest)


# CurrentAccount Class

class CurrentAccount(BankAccount):

    def __init__(self, account_number, balance, overdraft_limit):
        super().__init__(account_number, balance)
        self.overdraft_limit = overdraft_limit

    def withdraw(self, amount):

        if amount > 0 and amount <= self.get_balance() + self.overdraft_limit:

            self.set_balance(self.get_balance() - amount)

            print("Amount Withdrawn Successfully")

        else:
            print("Overdraft Limit Exceeded")


# Creating Objects

print("----- Savings Account -----")

s = SavingsAccount(101, 10000, 5)

s.deposit(2000)
s.withdraw(1000)
s.add_interest()

print("Savings Balance:", s.get_balance())


print("\n----- Current Account -----")

c = CurrentAccount(102, 5000, 2000)

c.deposit(1000)
c.withdraw(7000)

print("Current Balance:", c.get_balance())