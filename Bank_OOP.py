class Account:
  def __init__(self, name, balance=0):
    self.name = name
    self.balance = balance
    
  @property 
  def owner(self):
    return self.name
    
  def deposit(self, amount):
    if amount > 0:
      self.balance += amount
      return f"Deposited UGX {amount}"
    return f"Deposit not success!"
    
  def withdraw(self, amount):
    if 0 < amount <= self.balance:
      self.balance -= amount 
      return f"Withdrawn {amount}"
    return f"Invalid Amount"
  @property
  def show_balance(self):
    print(f"Current Balance: {self.balance}")
    
class Payments(Account): 
  def pay(self, number, amount, receiver):
    if 0 < amount <= self.balance:
      self.balance -= amount 
      return ( f"Payment to {receiver} of Amount: {amount} successful. \n Account Number: {number}"
               
    )
    return f"Payment failed! Insufficient funds!"
      
name = input("Whats your name? \n")

print(f"Account Name: {name}")

account = Payments(name)  

while True:
  print("\n Here's the list of options: \n ")
  print("1. Deposit")
  print("2. Withdraw")
  print("3. Pay")
  print("4. Show Balance")
  print("5. Exit! \n")

  choice = input("What do you choose?? \n")
  
  if choice == "1":
    amount = float(input("How much?  "))
    print(account.deposit(amount))
    account.show_balance
    

  elif choice == "2":
    amount = float(input("How much?  "))
    print(account.withdraw(amount))
    account.show_balance

  elif choice == "3":
    number = int(input("Account Number:  "))
    amount = float(input("How much:  "))
    receiver = input("Payment to: ")
    
    print(account.pay(number, amount, receiver))
    print(account.pay(number, amount, receiver))
    account.show_balance
    
  elif choice == "4":
    account.show_balance
    
  elif choice == "5":
    leave = input("Are  to exit? ").strip().lower()
    leave = input("Are  to exit? ").strip().lower()
    if leave == "yes": 
      break

    else:
      print("Try Again")
  
    
      
  
    




    