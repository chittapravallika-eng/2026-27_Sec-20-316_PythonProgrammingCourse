class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.__balance = balance
    def deposit(self, amount):
        self.__balance += amount
    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
        else:
            print("Insufficient balance")
    def display(self):
        print("Owner:", self.owner)
        print("Balance:", self.__balance)
name = input("Enter account holder name: ")
balance = float(input("Enter initial balance: "))
account = BankAccount(name, balance)
amount = float(input("Enter deposit amount: "))
account.deposit(amount)
amount = float(input("Enter withdrawal amount: "))
account.withdraw(amount)
account.display()