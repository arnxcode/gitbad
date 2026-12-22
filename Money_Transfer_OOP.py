from abc import ABC, abstractmethod 


class Transaction:
  def __init__(self, kind, amount):
    self.kind = kind
    self.amount = amount 

  def __str__(self):
    return f"{self.kind}: UGX{self.amount}"

class PaymentMethod(ABC):
  
  @abstractmethod
  def fee(self, amount):
    pass 
    
  @abstractmethod
  def name(self):
    pass 
    
class MobileMoney(PaymentMethod):
  def fee(self, amount):
    return amount * 0.01

  def name(self):
    return f"Mobile Money."

class BankTransfer(PaymentMethod):
  def fee(self, amount):
    return 500

  def name(self):
    return f"Bank Transfer."

class Account:
  def __init__(self, name, balance=0):
    self.name = name
    self.balance = balance
    self.history = [ ]
    
  @property 
  def owner(self):
    return self.name
    
  def deposit(self, amount):
    if amount > 0:
      self.balance += amount
      self.history.append(Transaction("Deposit", amount))
      return f"Deposited UGX {amount}"
    return f"Deposit not success!"
    
  def withdraw(self, amount):
    if 0 < amount <= self.balance:
      self.balance -= amount 
      self.history.append(Transaction("Withdraw", amount))
      return f"Withdrawn {amount}"
    return f"Invalid Amount"
  
  def show_balance(self):
    print( f"Current Balance: {self.balance}")

  def show_history(self):
    if not self.history:
      return f"No transactions yet!"
    for t in self.history:
      print(t)
    
class Payments(Account): 
  def pay(self, method, number, amount, receiver):
    fee = method.fee(amount)
    total = amount + fee

    if 0 < amount and total <= self.balance:
      self.balance -= total
      self.history.append(Transaction(f"{method.name()} payment to {receiver}", total))
      return ( f"{method.name()} payment to {receiver} of Amount: {amount} successful. \n Fee: UGX{fee} \n Account Number: {number}"
               
    )
    return f"Payment failed! Insufficient funds!"
      
name = input("Whats your name? \n")

print(f"Account Name: {name}")

account = Payments(name)  

while True:
  try:
    print("\n Here's the list of options: \n ")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Pay")
    print("4. Show Balance")
    print("5. Show history")
    print("6. Exit! \n")

    choice = input("What do you choose?? \n")
    
    if choice == "1":
      amount = float(input("How much?  "))
      print(account.deposit(amount))
      account.show_balance()
      

    elif choice == "2":
      amount = float(input("How much?  "))
      print(account.withdraw(amount))
      account.show_balance()

    elif choice == "3":
      print("1. Pay using Mobile Money. ")
      print("2. Pay using Bank Transfer.")

      way = input("Which way? \n")

      if way == "1":
        method = MobileMoney()

      elif way == "2":
        method = BankTransfer()
      else:
        print("Invalid method! Check again.")
        continue
      
      number = int(input("Account Number:  "))
      amount = float(input("How much:  "))
      receiver = input("Payment to: ")
      
      print(account.pay(number, method, amount, receiver))
      account.show_balance()
      
    elif choice == "4":
      account.show_balance()

    elif choice == "5":
      account.show_history()
      
    elif choice == "6":
      leave = input("Are you sure to exit? ").strip().lower()
      if leave == "yes": 
        break

      else:
        print("Try Again")

  except ValueError:
    print("Invalid input! Please enter numbers only where a number is needed.")