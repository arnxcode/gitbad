class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited UGX {amount:,}")
        else:
            print("Invalid deposit.")

    def show_balance(self):
        print(f"Current balance: UGX {self.__balance:,}")

account1 = BankAccount("Arnold", 50000)

account1.deposit(20000)
account1.show_balance()