# 1-m
class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"{amount} summa balansga qo'shildi")

    def withdraw(self, amount):
        self.balance -=amount
        print(f"{amount} summa balansdan yechildi")

    def info(self):
        print(f"egasi: {self.owner}, balansi: {self.balance}")

u1 = BankAccount("Ali", 100000)
u1.info()

u1.deposit(70000)
u1.info()

u1.withdraw(50000)
u1.info()
